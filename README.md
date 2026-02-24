# `nginx-init`
A tiny, interactive command‑line wizard that helps you generate clean, production‑ready Nginx server blocks without memorizing syntax or hunting down templates.

`nginx-init` walks you through the essentials:

- domain name  
- project root (defaults to your current directory)  
- mode (static vs proxy)  
- app port (when proxying)  
- optional API proxy (port + path prefix)  
- and more  

The result is a tidy Nginx config file you can drop directly into `/etc/nginx/sites-available`.

---

## Why this exists
If you’ve ever:

- spun up a quick Node app  
- deployed a static site  
- or needed a reverse proxy for an API  

…you’ve probably found yourself Googling “nginx config example” for the hundredth time.

`nginx-init` removes that friction.  
It’s a simple, guided setup that generates exactly what you need — nothing more, nothing less.

---

## Features
- Interactive CLI wizard  
- Sensible defaults (like using your current directory as the root)  
- Reverse‑proxy support (great for Node apps)  
- Optional API proxy block  
- Clean, readable output  
- No dependencies beyond Python 3  

---

## Installation
### pip (recommended)

Local install from this repo:

```bash
python -m pip install .
```

Or an editable install for development:

```bash
python -m pip install -e .
```

### From source (no install)

Clone the repo and make the script executable (Linux/WSL):

```bash
git clone https://github.com/yourusername/nginx-init.git
cd nginx-init
chmod +x nginx-init
```

Python 3 is required. If you prefer, you can also run it explicitly:

```bash
python3 ./nginx-init
```

(Optional) Add it to your PATH:

```bash
sudo ln -s $(pwd)/nginx-init /usr/local/bin/nginx-init
```

---

## Usage
From inside your project directory:

```bash
nginx-init
```

On Windows, run it via Python:

```powershell
python .\nginx-init
```

---

## OS packages (apt / rpm)
This repo includes starter packaging files for building your own `.deb` and `.rpm`.

- Debian/Ubuntu (build `.deb`): use the files in [debian](debian)
- RPM (build `.rpm`): use [packaging/rpm/nginx-init.spec](packaging/rpm/nginx-init.spec)

Build instructions: [packaging/BUILDING.md](packaging/BUILDING.md)

Publishing/submission notes: [packaging/PUBLISHING.md](packaging/PUBLISHING.md)

You’ll be prompted for:

- **Domain name**  
- **Root path** (defaults to your current directory)  
- **Mode** (`static` or `proxy`)  
- **App port** (in `proxy` mode)  
- **API proxy (optional)**: port + path prefix (defaults to `/api/`)  
- **Output file (optional)** (otherwise prints to stdout)  

When finished, the tool outputs a complete Nginx server block.

---

## Example Output
```nginx
server {
    server_name example.com;

    root /var/www/example;

    location / {
        proxy_pass http://localhost:3000;
    }

    location /api/ {
        proxy_pass http://localhost:4000;
    }
}
```

---

## Where to put the file
Save the generated config to:

```
/etc/nginx/sites-available/yourdomain
```

Then enable it:

```bash
sudo ln -s /etc/nginx/sites-available/yourdomain /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

---

## Roadmap
- SSL/Certbot integration  
- Multiple API routes  
- Static‑site presets  
- PM2 ecosystem support  
- YAML/JSON config export  

---

## Contributing
Pull requests are welcome.  
If you have ideas for new presets or improvements to the wizard, open an issue and let’s discuss.

---

## License
MIT License.

---

## SSL (recommended)
This tool generates an HTTP server block.
For HTTPS, it’s recommended to use Certbot to obtain and manage certificates (and let it modify your Nginx config as needed).

