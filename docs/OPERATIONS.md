# Operations lessons

Real lessons from running three WordPress labs 24x7.

## wp-cli memory
Always run wp-cli with `php -d memory_limit=512M`. The default 128M OOMs with heavy plugins; a failed install reports status missing and must not get a registry row.

## Plugin install and activation
Check whether the plugin folder exists / `plugin get <slug>` first. Verify activation via `option get active_plugins` — plugins can self-deactivate on a missing dependency even after reporting success.

## Downloads
downloads.wordpress.org can truncate transfers (curl error 18). Use a Range-resume downloader and verify with `unzip -t` before installing.

## WooCommerce dependency
WooCommerce extensions need WooCommerce core present and active first. WooCommerce activation publishes Shop/Cart/Checkout pages, which can trip a broken plugin's publish hook.

## Broken plugin recovery
If a plugin fatals wp-cli itself, deactivate it by renaming its folder, then verify with `ls -d`.

## Systemd units
Units can vanish after VM replacement. Restore all three from `~/.config/systemd/user/` to `/etc/systemd/system/`, run daemon-reload, enable them, restart only dead labs, and verify HTTP 200 on ports 8080, 8081 and 8082.

Credit: Priyanshu Kumar Thakur.
