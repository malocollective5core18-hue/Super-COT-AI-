# Adapter: Laravel
| Need | Command |
|---|---|
| Unit/feature tests | `php artisan test` |
| Migrations | `php artisan migrate`; rollback `php artisan migrate:rollback --step=1` |
| Static analysis | `vendor/bin/phpstan analyse` (if installed) |
| Dependency audit | `composer audit` |
/unslop hints: routes without `auth` middleware or policies; `$guarded = []` mass assignment; `APP_DEBUG=true` in production; queries without tenant scope; `dd()`/`dump()` left in code; unused service providers.
