using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Net;
using System.Net.NetworkInformation;
using System.Net.Sockets;
using System.Reflection;
using System.Text;
using System.Threading;
using System.Windows.Forms;

namespace EscapeGamesLauncher
{
    static class Program
    {
        public const int PORT_DEFAUT = 8000;
        public const int PORT_MAX = 8010;

        [STAThread]
        static void Main(string[] args)
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);

            bool createdNew;
            using (Mutex mutex = new Mutex(true, "EscapeGamesCM1CM2_Launcher_Single", out createdNew))
            {
                if (!createdNew)
                {
                    int portActif = TrouverServeurActif();
                    if (portActif <= 0) portActif = LirePortMemo(PORT_DEFAUT);
                    OuvrirNavigateur("http://127.0.0.1:" + portActif + "/enseignant.html");
                    return;
                }

                string dossier = TrouverDossierProjet();
                if (string.IsNullOrEmpty(dossier))
                {
                    MessageBox.Show(
                        "Impossible de trouver le dossier des escape games (serveur.py / enseignant.html).\n\n" +
                        "Placez Escape-Games.exe dans le dossier du projet.",
                        "Escape Games", MessageBoxButtons.OK, MessageBoxIcon.Error);
                    return;
                }

                EnregistrerFichierAppData("dossier-projet.txt", dossier);
                Application.Run(new TrayApp(dossier));
            }
        }

        public static int TrouverServeurActif()
        {
            for (int p = PORT_DEFAUT; p <= PORT_MAX; p++)
            {
                if (EstNotreServeur(p)) return p;
            }
            return 0;
        }

        public static bool EstNotreServeur(int port)
        {
            try
            {
                HttpWebRequest req = (HttpWebRequest)WebRequest.Create("http://127.0.0.1:" + port + "/api/info");
                req.Method = "GET";
                req.Timeout = 500;
                using (HttpWebResponse resp = (HttpWebResponse)req.GetResponse())
                {
                    if ((int)resp.StatusCode != 200) return false;
                    using (StreamReader sr = new StreamReader(resp.GetResponseStream(), Encoding.UTF8))
                    {
                        string body = sr.ReadToEnd();
                        if (body.Contains("\"ip\"") && body.Contains("\"port\"")) return true;
                    }
                }
            }
            catch { }

            // Repli : vérifier si notre serveur statique autonome répond
            try
            {
                HttpWebRequest req = (HttpWebRequest)WebRequest.Create("http://127.0.0.1:" + port + "/enseignant.html");
                req.Method = "GET";
                req.Timeout = 500;
                using (HttpWebResponse resp = (HttpWebResponse)req.GetResponse())
                {
                    if ((int)resp.StatusCode != 200) return false;
                    string serverHeader = resp.Headers["X-Escape-Games"] ?? "";
                    if (serverHeader == "autonome") return true;
                }
            }
            catch { }
            return false;
        }

        public static bool EstPortLibre(int port)
        {
            try
            {
                IPEndPoint[] actifs = IPGlobalProperties.GetIPGlobalProperties().GetActiveTcpListeners();
                foreach (IPEndPoint ep in actifs)
                {
                    if (ep.Port == port) return false;
                }
            }
            catch { }

            TcpListener test = null;
            try
            {
                test = new TcpListener(IPAddress.Any, port);
                test.Server.ExclusiveAddressUse = true;
                test.Start();
                return true;
            }
            catch
            {
                return false;
            }
            finally
            {
                if (test != null)
                {
                    try { test.Stop(); } catch { }
                }
            }
        }

        private static bool EstDossierValide(string dir)
        {
            return !string.IsNullOrEmpty(dir)
                && File.Exists(Path.Combine(dir, "enseignant.html"))
                && File.Exists(Path.Combine(dir, "index.html"));
        }

        private static string TrouverDossierProjet()
        {
            string baseDir = AppDomain.CurrentDomain.BaseDirectory.TrimEnd(Path.DirectorySeparatorChar, Path.AltDirectorySeparatorChar);
            if (EstDossierValide(baseDir)) return baseDir;

            string parent = Path.GetDirectoryName(baseDir);
            if (EstDossierValide(parent)) return parent;

            string memo = LireFichierAppData("dossier-projet.txt");
            if (EstDossierValide(memo)) return memo;

            if (EstDossierValide(@"E:\IDRISS\PROJET ESCAPE GAMES"))
                return @"E:\IDRISS\PROJET ESCAPE GAMES";

            using (FolderBrowserDialog dlg = new FolderBrowserDialog())
            {
                dlg.Description = "Choisissez le dossier contenant les escape games (enseignant.html)";
                if (dlg.ShowDialog() == DialogResult.OK && EstDossierValide(dlg.SelectedPath))
                    return dlg.SelectedPath;
            }
            return null;
        }

        public static void EnregistrerFichierAppData(string nom, string contenu)
        {
            try
            {
                string dir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "EscapeGames");
                Directory.CreateDirectory(dir);
                File.WriteAllText(Path.Combine(dir, nom), contenu, Encoding.UTF8);
            }
            catch { }
        }

        public static string LireFichierAppData(string nom)
        {
            try
            {
                string p = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "EscapeGames", nom);
                if (File.Exists(p)) return File.ReadAllText(p, Encoding.UTF8).Trim();
            }
            catch { }
            return null;
        }

        public static int LirePortMemo(int defaut)
        {
            int p;
            string s = LireFichierAppData("port-actif.txt");
            if (!string.IsNullOrEmpty(s) && int.TryParse(s, out p) && p >= 1024 && p <= 65535)
                return p;
            return defaut;
        }

        public static void OuvrirNavigateur(string url)
        {
            try
            {
                Process.Start(new ProcessStartInfo(url) { UseShellExecute = true });
            }
            catch (Exception ex)
            {
                MessageBox.Show("Impossible d'ouvrir le navigateur : " + ex.Message, "Escape Games",
                    MessageBoxButtons.OK, MessageBoxIcon.Warning);
            }
        }
    }

    class TrayApp : ApplicationContext
    {
        private readonly string _dossier;
        private readonly NotifyIcon _tray;
        private Process _pythonProc;
        private FallbackStaticServer _fallbackServer;
        private bool _lanceParMoi = false;
        private volatile int _port = Program.PORT_DEFAUT;
        private volatile string _etatTexte = "Démarrage...";
        private readonly ToolStripMenuItem _itemEtat;
        private readonly ToolStripMenuItem _itemCopier;
        private string _ipLocale = "127.0.0.1";

        public TrayApp(string dossier)
        {
            _dossier = dossier;
            _ipLocale = TrouverIpLocale();

            ContextMenuStrip menu = new ContextMenuStrip();
            ToolStripMenuItem itemTitre = new ToolStripMenuItem("Escape Games CM1-CM2");
            itemTitre.Enabled = false;
            itemTitre.Font = new Font(itemTitre.Font, FontStyle.Bold);
            menu.Items.Add(itemTitre);
            _itemEtat = new ToolStripMenuItem("Démarrage...");
            _itemEtat.Enabled = false;
            menu.Items.Add(_itemEtat);
            menu.Items.Add(new ToolStripSeparator());

            ToolStripMenuItem itemProf = new ToolStripMenuItem("Ouvrir l'espace enseignant");
            itemProf.Click += delegate { Program.OuvrirNavigateur("http://127.0.0.1:" + _port + "/enseignant.html"); };
            menu.Items.Add(itemProf);

            ToolStripMenuItem itemEleves = new ToolStripMenuItem("Ouvrir la vue élèves");
            itemEleves.Click += delegate { Program.OuvrirNavigateur("http://127.0.0.1:" + _port + "/"); };
            menu.Items.Add(itemEleves);

            _itemCopier = new ToolStripMenuItem("Copier l'adresse des élèves (" + _ipLocale + ":" + _port + ")");
            _itemCopier.Click += delegate { CopierAdresseEleves(); };
            menu.Items.Add(_itemCopier);

            menu.Items.Add(new ToolStripSeparator());

            ToolStripMenuItem itemRaccourci = new ToolStripMenuItem("Créer un raccourci sur le Bureau");
            itemRaccourci.Click += delegate { CreerRaccourciBureau(); };
            menu.Items.Add(itemRaccourci);

            ToolStripMenuItem itemDossier = new ToolStripMenuItem("Ouvrir le dossier des jeux");
            itemDossier.Click += delegate {
                try { Process.Start("explorer.exe", _dossier); } catch { }
            };
            menu.Items.Add(itemDossier);

            menu.Items.Add(new ToolStripSeparator());

            ToolStripMenuItem itemQuitter = new ToolStripMenuItem("Arrêter le serveur et quitter");
            itemQuitter.Click += delegate { Quitter(); };
            menu.Items.Add(itemQuitter);

            menu.Opening += delegate {
                _itemEtat.Text = _etatTexte + " (port " + _port + ")";
                _itemCopier.Text = "Copier l'adresse des élèves (" + _ipLocale + ":" + _port + ")";
            };

            _tray = new NotifyIcon();
            _tray.Icon = CreerIcone();
            _tray.Text = "Escape Games — démarrage...";
            _tray.ContextMenuStrip = menu;
            _tray.Visible = true;
            _tray.DoubleClick += delegate { Program.OuvrirNavigateur("http://127.0.0.1:" + _port + "/enseignant.html"); };

            Thread t = new Thread(DemarrerServeurEtOuvrir);
            t.IsBackground = true;
            t.Start();
        }

        private void DemarrerServeurEtOuvrir()
        {
            int dejaActif = Program.TrouverServeurActif();
            if (dejaActif > 0)
            {
                _port = dejaActif;
                Program.EnregistrerFichierAppData("port-actif.txt", _port.ToString());
                _etatTexte = "Serveur déjà actif";
                MajTooltip("Escape Games prêt — port " + _port);
                Program.OuvrirNavigateur("http://127.0.0.1:" + _port + "/enseignant.html");
                return;
            }

            int portLibre = 0;
            for (int p = Program.PORT_DEFAUT; p <= Program.PORT_MAX; p++)
            {
                if (Program.EstPortLibre(p))
                {
                    portLibre = p;
                    break;
                }
            }
            if (portLibre == 0)
            {
                MessageBox.Show(
                    "Aucun port disponible entre 8000 et 8010 pour démarrer le serveur Escape Games.",
                    "Escape Games", MessageBoxButtons.OK, MessageBoxIcon.Error);
                Quitter();
                return;
            }
            _port = portLibre;
            Program.EnregistrerFichierAppData("port-actif.txt", _port.ToString());

            string pythonExe = TrouverPython();
            if (!string.IsNullOrEmpty(pythonExe) && File.Exists(Path.Combine(_dossier, "serveur.py")))
            {
                if (LancerPython(pythonExe, _port))
                {
                    _lanceParMoi = true;
                    _etatTexte = "Serveur actif (suivi en direct)";
                    MajTooltip("Escape Games prêt — élèves : http://" + _ipLocale + ":" + _port + "/");
                    Program.OuvrirNavigateur("http://127.0.0.1:" + _port + "/enseignant.html");
                    string notePort = _port != Program.PORT_DEFAUT ? " (port 8000 occupé par un autre programme, bascule sur " + _port + ")" : "";
                    AfficherBulle("Escape Games prêt" + notePort, "Espace enseignant ouvert.\nAdresse élèves : http://" + _ipLocale + ":" + _port + "/");
                    return;
                }
            }

            // Repli sans Python (poste d'un collègue sans Python installé)
            try
            {
                _fallbackServer = new FallbackStaticServer(_dossier, _port);
                _fallbackServer.Start();
                _lanceParMoi = true;
                _etatTexte = "Mode autonome (sans Python)";
                MajTooltip("Escape Games (mode simple) — port " + _port);
                Program.OuvrirNavigateur("http://127.0.0.1:" + _port + "/enseignant.html");
                AfficherBulle("Escape Games prêt (mode simple)", "Python n'est pas installé : tous les jeux et tests d'énigmes fonctionnent (sans suivi en direct).");
            }
            catch (Exception ex)
            {
                MessageBox.Show(
                    "Impossible de démarrer le serveur sur le port " + _port + ".\n\nDétail : " + ex.Message,
                    "Escape Games", MessageBoxButtons.OK, MessageBoxIcon.Error);
                Quitter();
            }
        }

        private string TrouverPython()
        {
            string[] candidats = new string[] { "python", "py" };
            foreach (string cmd in candidats)
            {
                string args = cmd == "py" ? "-3 --version" : "--version";
                if (TesterPython(cmd, args)) return cmd;
            }

            string localApp = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
            List<string> chemins = new List<string>();
            string pyPrograms = Path.Combine(localApp, "Programs", "Python");
            if (Directory.Exists(pyPrograms))
            {
                foreach (string d in Directory.GetDirectories(pyPrograms, "Python*"))
                    chemins.Add(Path.Combine(d, "python.exe"));
            }
            for (int v = 315; v >= 38; v--)
                chemins.Add(@"C:\Python" + v + @"\python.exe");

            foreach (string p in chemins)
            {
                if (File.Exists(p) && TesterPython(p, "--version")) return p;
            }
            return null;
        }

        private bool TesterPython(string exe, string args)
        {
            try
            {
                ProcessStartInfo psi = new ProcessStartInfo(exe, args);
                psi.CreateNoWindow = true;
                psi.UseShellExecute = false;
                psi.RedirectStandardOutput = true;
                psi.RedirectStandardError = true;
                using (Process p = Process.Start(psi))
                {
                    p.WaitForExit(1500);
                    return p.ExitCode == 0;
                }
            }
            catch
            {
                return false;
            }
        }

        private bool LancerPython(string pythonExe, int port)
        {
            try
            {
                string args = (pythonExe == "py" ? "-3 " : "") + "serveur.py " + port;
                ProcessStartInfo psi = new ProcessStartInfo(pythonExe, args);
                psi.WorkingDirectory = _dossier;
                psi.CreateNoWindow = true;
                psi.UseShellExecute = false;
                psi.WindowStyle = ProcessWindowStyle.Hidden;
                psi.RedirectStandardOutput = true;
                psi.RedirectStandardError = true;
                psi.StandardOutputEncoding = Encoding.UTF8;
                psi.StandardErrorEncoding = Encoding.UTF8;

                _pythonProc = new Process();
                _pythonProc.StartInfo = psi;
                _pythonProc.Start();

                _pythonProc.BeginOutputReadLine();
                _pythonProc.BeginErrorReadLine();

                for (int i = 0; i < 40; i++)
                {
                    if (_pythonProc.HasExited) return false;
                    if (Program.EstNotreServeur(port)) return true;
                    Thread.Sleep(150);
                }
                return Program.EstNotreServeur(port);
            }
            catch
            {
                return false;
            }
        }

        private void MajTooltip(string texte)
        {
            if (texte.Length > 63) texte = texte.Substring(0, 60) + "...";
            _tray.Text = texte;
        }

        private void AfficherBulle(string titre, string texte)
        {
            try
            {
                _tray.BalloonTipTitle = titre;
                _tray.BalloonTipText = texte;
                _tray.BalloonTipIcon = ToolTipIcon.Info;
                _tray.ShowBalloonTip(3500);
            }
            catch { }
        }

        private void CopierAdresseEleves()
        {
            string url = "http://" + _ipLocale + ":" + _port + "/";
            try
            {
                Clipboard.SetText(url);
                AfficherBulle("Adresse copiée", url);
            }
            catch { }
        }

        private void CreerRaccourciBureau()
        {
            try
            {
                string bureau = Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory);
                string lnk = Path.Combine(bureau, "Escape Games.lnk");
                string exe = Assembly.GetExecutingAssembly().Location;

                Type shellType = Type.GetTypeFromProgID("WScript.Shell");
                object shell = Activator.CreateInstance(shellType);
                object shortcut = shellType.InvokeMember("CreateShortcut", BindingFlags.InvokeMethod, null, shell, new object[] { lnk });
                Type scType = shortcut.GetType();
                scType.InvokeMember("TargetPath", BindingFlags.SetProperty, null, shortcut, new object[] { exe });
                scType.InvokeMember("WorkingDirectory", BindingFlags.SetProperty, null, shortcut, new object[] { _dossier });
                scType.InvokeMember("Description", BindingFlags.SetProperty, null, shortcut, new object[] { "Lancer les Escape Games CM1-CM2" });
                scType.InvokeMember("Save", BindingFlags.InvokeMethod, null, shortcut, null);

                AfficherBulle("Raccourci créé", "Le raccourci « Escape Games » a été ajouté sur le Bureau.");
            }
            catch (Exception ex)
            {
                MessageBox.Show("Impossible de créer le raccourci : " + ex.Message, "Escape Games",
                    MessageBoxButtons.OK, MessageBoxIcon.Warning);
            }
        }

        private void Quitter()
        {
            _tray.Visible = false;
            if (_lanceParMoi)
            {
                try
                {
                    HttpWebRequest req = (HttpWebRequest)WebRequest.Create("http://127.0.0.1:" + _port + "/api/arreter");
                    req.Method = "POST";
                    req.Timeout = 800;
                    using (req.GetResponse()) { }
                }
                catch { }

                try
                {
                    if (_pythonProc != null && !_pythonProc.HasExited)
                    {
                        _pythonProc.Kill();
                    }
                }
                catch { }

                try
                {
                    if (_fallbackServer != null) _fallbackServer.Stop();
                }
                catch { }
            }
            _tray.Dispose();
            Application.Exit();
        }

        private static string TrouverIpLocale()
        {
            try
            {
                using (Socket s = new Socket(AddressFamily.InterNetwork, SocketType.Dgram, 0))
                {
                    s.Connect("8.8.8.8", 80);
                    IPEndPoint endPoint = s.LocalEndPoint as IPEndPoint;
                    if (endPoint != null) return endPoint.Address.ToString();
                }
            }
            catch { }
            return "127.0.0.1";
        }

        private static Icon CreerIcone()
        {
            try
            {
                Icon assoc = Icon.ExtractAssociatedIcon(Assembly.GetExecutingAssembly().Location);
                if (assoc != null) return assoc;
            }
            catch { }

            Bitmap bmp = new Bitmap(32, 32);
            using (Graphics g = Graphics.FromImage(bmp))
            {
                g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
                using (SolidBrush bg = new SolidBrush(Color.FromArgb(20, 42, 107)))
                    g.FillEllipse(bg, 1, 1, 30, 30);
                using (Pen border = new Pen(Color.FromArgb(240, 215, 122), 2.5f))
                    g.DrawEllipse(border, 2, 2, 28, 28);
                using (Font f = new Font("Georgia", 13f, FontStyle.Bold, GraphicsUnit.Pixel))
                using (SolidBrush gold = new SolidBrush(Color.FromArgb(240, 215, 122)))
                {
                    StringFormat sf = new StringFormat();
                    sf.Alignment = StringAlignment.Center;
                    sf.LineAlignment = StringAlignment.Center;
                    g.DrawString("EG", f, gold, new RectangleF(1, 2, 30, 29), sf);
                }
            }
            return Icon.FromHandle(bmp.GetHicon());
        }
    }

    class FallbackStaticServer
    {
        private readonly string _root;
        private readonly HttpListener _listener;
        private volatile bool _running;

        private static readonly Dictionary<string, string> MimeTypes = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase)
        {
            { ".html", "text/html; charset=utf-8" },
            { ".htm", "text/html; charset=utf-8" },
            { ".js", "application/javascript; charset=utf-8" },
            { ".css", "text/css; charset=utf-8" },
            { ".json", "application/json; charset=utf-8" },
            { ".webmanifest", "application/manifest+json; charset=utf-8" },
            { ".svg", "image/svg+xml" },
            { ".png", "image/png" },
            { ".jpg", "image/jpeg" },
            { ".jpeg", "image/jpeg" },
            { ".webp", "image/webp" },
            { ".gif", "image/gif" },
            { ".mp3", "audio/mpeg" },
            { ".wav", "audio/wav" },
            { ".ogg", "audio/ogg" },
            { ".mp4", "video/mp4" },
            { ".webm", "video/webm" },
            { ".vtt", "text/vtt; charset=utf-8" },
            { ".pdf", "application/pdf" },
            { ".woff2", "font/woff2" },
            { ".woff", "font/woff" },
            { ".txt", "text/plain; charset=utf-8" },
            { ".md", "text/markdown; charset=utf-8" }
        };

        public FallbackStaticServer(string root, int port)
        {
            _root = Path.GetFullPath(root);
            _listener = new HttpListener();
            _listener.Prefixes.Add("http://127.0.0.1:" + port + "/");
        }

        public void Start()
        {
            _running = true;
            _listener.Start();
            Thread t = new Thread(ListenLoop);
            t.IsBackground = true;
            t.Start();
        }

        public void Stop()
        {
            _running = false;
            try { _listener.Stop(); } catch { }
            try { _listener.Close(); } catch { }
        }

        private void ListenLoop()
        {
            while (_running)
            {
                try
                {
                    HttpListenerContext ctx = _listener.GetContext();
                    ThreadPool.QueueUserWorkItem(delegate { Handle(ctx); });
                }
                catch
                {
                    if (!_running) break;
                }
            }
        }

        private void Handle(HttpListenerContext ctx)
        {
            try
            {
                ctx.Response.Headers["X-Escape-Games"] = "autonome";
                string rawPath = Uri.UnescapeDataString(ctx.Request.Url.AbsolutePath);
                if (rawPath == "/prof" || rawPath == "/eg")
                {
                    ctx.Response.StatusCode = 302;
                    ctx.Response.RedirectLocation = "/enseignant.html";
                    ctx.Response.Close();
                    return;
                }
                if (rawPath.StartsWith("/api/"))
                {
                    ctx.Response.StatusCode = 404;
                    ctx.Response.Close();
                    return;
                }

                string rel = rawPath.TrimStart('/').Replace('/', Path.DirectorySeparatorChar);
                string target = Path.GetFullPath(Path.Combine(_root, rel));
                if (!target.StartsWith(_root, StringComparison.OrdinalIgnoreCase))
                {
                    ctx.Response.StatusCode = 403;
                    ctx.Response.Close();
                    return;
                }
                if (Directory.Exists(target))
                    target = Path.Combine(target, "index.html");

                if (!File.Exists(target))
                {
                    ctx.Response.StatusCode = 404;
                    ctx.Response.Close();
                    return;
                }

                string ext = Path.GetExtension(target);
                string mime;
                if (!MimeTypes.TryGetValue(ext, out mime)) mime = "application/octet-stream";
                ctx.Response.ContentType = mime;

                byte[] bytes = File.ReadAllBytes(target);
                ctx.Response.ContentLength64 = bytes.Length;
                if (ctx.Request.HttpMethod != "HEAD")
                    ctx.Response.OutputStream.Write(bytes, 0, bytes.Length);
                ctx.Response.Close();
            }
            catch
            {
                try { ctx.Response.Close(); } catch { }
            }
        }
    }
}
