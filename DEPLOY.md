# Putting the Emryq website live on the Vultr server

These steps assume an **Ubuntu** server with **Nginx**. If your server runs Apache, or already hosts other sites behind something like cPanel, Plesk or Docker, say so and the steps can be adjusted. Other Nginx sites on the same server are fine: this adds its own config next to theirs.

The site is plain HTML, CSS and JavaScript. There's no database, no PHP and nothing to build.

## Before you start

1. **Fill in your details** at the top of `main.js`:
   - `whatsapp`: your number in international format, digits only, for example `254712345678`
   - `whatsappDisplay`: how it should appear, for example `+254 712 345 678`
   - `email`: for example `info@emryq.co.ke`
   - `linkedin`: the full URL of the LinkedIn page. The LinkedIn button stays hidden until this is set.
2. **Use the same email everywhere.** If the email isn't `hello@emryq.co.ke`, also change it in `index.html` (search for `hello@emryq.co.ke`; it appears in the hidden business details Google reads) and in `llms.txt`.
3. **If the domain isn't emryq.co.ke**, replace `emryq.co.ke` in `index.html`, `robots.txt`, `sitemap.xml`, `llms.txt` and `deploy/emryq.conf`.
4. Find your server's **IPv4 address** (and IPv6 address, if it has one) in the Vultr dashboard under Products > your server.

## 1. Point the domain at the server (DNS)

At your registrar (or wherever the domain's DNS is managed), create these records:

| Type | Name / Host | Value | TTL |
|------|-------------|-------|-----|
| A    | `@`         | your server's IPv4 address | 3600 |
| A    | `www`       | your server's IPv4 address | 3600 |
| AAAA | `@`         | your server's IPv6 address (only if it has one) | 3600 |
| AAAA | `www`       | your server's IPv6 address (only if it has one) | 3600 |

Remove any older A or AAAA records for `@` and `www` that point somewhere else, such as a registrar's parking page. Changes usually show up within an hour, though .co.ke can take longer. To check, run `ping emryq.co.ke` and confirm it shows your server's IP.

If you buy **emryq.com** too, add the same records for it.

### Email with Truehost (website on Vultr)

The plan is for email (for example info@emryq.co.ke) to be hosted by Truehost while the website runs on Vultr. Both can share the domain:

- **Website records:** only the `@` and `www` A records (and AAAA, if used) point to Vultr, as in the table above.
- **Email records:** keep every email record Truehost gives you. That means the **MX** records, the **TXT** record starting `v=spf1` (SPF), the **DKIM** TXT record, and any `mail`, `webmail` or `autodiscover` records. Copy the exact values from the Truehost email or cPanel dashboard; don't type them from memory.
- **If Truehost manages your DNS** (the domain uses Truehost nameservers), edit the records in Truehost's DNS zone editor. Change only `@` and `www` to the Vultr IP and leave the email records alone. If Truehost hosting created an A record for `@` pointing to its own server, that's the one to change.
- **Add a DMARC record** once email works, so other servers trust your mail: TXT record, name `_dmarc`, value `v=DMARC1; p=none; rua=mailto:info@emryq.co.ke`.
- **Test it:** send an email from the new address to a Gmail account. It should arrive in the inbox, not spam. In Gmail, "Show original" should say PASS for SPF and DKIM.

Then put the address in `main.js`, `index.html` and `llms.txt` (see "Before you start").

## 2. Install Nginx and Certbot (skip whatever is already installed)

Connect with `ssh root@YOUR_SERVER_IP`, then run:

```bash
sudo apt update
sudo apt install -y nginx certbot python3-certbot-nginx
sudo ufw allow 'Nginx Full'   # only if the ufw firewall is active
```

Also check the Vultr firewall (Network > Firewall in the dashboard) if you use one. It must allow ports 80 and 443.

## 3. Upload the site

From your own computer, inside the `emryq-website` folder, run:

```bash
ssh root@YOUR_SERVER_IP "mkdir -p /var/www/emryq"
scp -r index.html styles.css main.js robots.txt sitemap.xml llms.txt assets root@YOUR_SERVER_IP:/var/www/emryq/
```

(`rsync -av --exclude deploy --exclude DEPLOY.md ./ root@YOUR_SERVER_IP:/var/www/emryq/` does the same and only copies changed files on later updates.)

## 4. Turn on the Nginx config

From your computer, copy the config up:

```bash
scp deploy/emryq.conf root@YOUR_SERVER_IP:~/
```

Then on the server:

```bash
sudo cp ~/emryq.conf /etc/nginx/sites-available/emryq.conf
sudo ln -s /etc/nginx/sites-available/emryq.conf /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

`nginx -t` must say "syntax is ok" before you reload. Visit `http://emryq.co.ke` and the site should load, without HTTPS for now.

## 5. Add HTTPS (free, from Let's Encrypt)

Run this once DNS points at the server:

```bash
sudo certbot --nginx -d emryq.co.ke -d www.emryq.co.ke
```

Choose the option to redirect HTTP to HTTPS. Certbot renews the certificate automatically, and you can confirm that with `sudo certbot renew --dry-run`.

If you also own emryq.com, uncomment the redirect block at the bottom of `emryq.conf`, reload Nginx, then run `sudo certbot --nginx -d emryq.com -d www.emryq.com`.

## 6. Check it

- `https://emryq.co.ke` loads with a padlock.
- `http://` and `www.` addresses both end up on `https://emryq.co.ke`.
- The WhatsApp buttons open a chat with your number.
- The quote form opens WhatsApp with the customer's message filled in.

## Updating the site later

Edit the files, then copy them up again with the same `scp` or `rsync` command. There's nothing to restart.

## After launch: get found on Google and in AI answers

The site already includes search titles and descriptions, share previews for WhatsApp and social media, structured business and FAQ data that Google reads, a `robots.txt` that welcomes search engines and AI assistants, and an `llms.txt` summary for AI tools. To get it indexed:

1. **Google Search Console** (search.google.com/search-console): add `emryq.co.ke` as a Domain property and verify it with the TXT record it gives you (add it at your DNS provider). Then go to Sitemaps and submit `https://emryq.co.ke/sitemap.xml`, and use URL Inspection > Request indexing on the home page.
2. **Bing Webmaster Tools** (bing.com/webmasters): sign in and choose "Import from Google Search Console". Bing's index also feeds ChatGPT search and Microsoft Copilot.
3. **Google Business Profile**: set the website to `https://emryq.co.ke`. This matters most for "web designer Nairobi" searches and Google Maps.
4. **Check the structured data** at search.google.com/test/rich-results by entering the site's address. It should find the business and FAQ data with no errors.
5. **Check share previews** by pasting the link into a WhatsApp chat to yourself. It should show the Emryq logo and photo.
6. **Links back to the site**: add the link to the Facebook page, LinkedIn page, WhatsApp Business profile and email signature, and ask past clients to link to you from their sites, for example "Website by Emryq" in their footer. Links from other sites help rankings.

Whenever you change the site, update the `<lastmod>` date in `sitemap.xml`.
