ASPL website - deployment notes
================================
Plain HTML/CSS, no builder or database. Upload everything in this folder
(including the hidden .htaccess file) to the site's root folder (public_html)
in GoDaddy cPanel File Manager.

Keep on the server: ASPLMemberApplication.pdf (the Join page links to it).
Before launch: back up the current public_html.
After launch: turn on SSL in GoDaddy, then uncomment the two HTTPS lines in .htaccess.
Old addresses (/styled/, /styled-2/ ...) redirect to the new pages automatically.
