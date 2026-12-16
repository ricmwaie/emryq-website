# Emryq Enterprises website

Static site for https://emryq.co.ke (HTML, CSS and JavaScript, no build step).

- Contact details (WhatsApp, email, LinkedIn) are set at the top of `main.js`.
- Quote-form enquiries open in WhatsApp and, when `web3formsKey` in `main.js` is filled in, are also emailed via Web3Forms (free, 250 a month) to the address the key was created with. To change that address, make a new key at web3forms.com.
- Service pages (`/web-design-nairobi/` and the others) are generated: edit `tools/build-service-pages.py`, then run `python3 tools/build-service-pages.py`.
- Deployment and DNS notes: `DEPLOY.md`. Nginx config: `deploy/emryq.conf`.
- To update the live site, push here, then on the server run: `cd /var/www/emryq && git pull`
