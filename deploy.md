

set DJANGO_SETTINGS_MODULE=config.settings.development
python manage.py runserver


ng build --configuration production


git add . & git add -f frontend/dist/ & git commit -m "first commit" & git push -u origin maingit add . & git add -f frontend/dist/ & git commit -m "first commit" & git push -u origin main


source /home/hamoudsc/virtualenv/barmha.com/3.12/bin/activate && cd /home/hamoudsc/barmha.com



find . -mindepth 1 -maxdepth 1 \
  ! -name 'static' \
  ! -name 'staticfiles' \
  ! -name 'passenger_wsgi.py' \
  ! -name '.htaccess' \
  ! -name 'stderr.log' \
  ! -name '.env' \
  ! -name 'media' \
  ! -name 'logs' \
  -exec rm -rf -- {} + \
&& git clone --depth=1 --config pack.threads=1 https://github.com/muhammadhamoud/barmha-backend.git barmha_backend

mkdir -p /home/hamoudsc/barmha.com/barmha_backend/staticfile /home/hamoudsc/barmha.com/barmha_backend/static




find . -mindepth 1 -maxdepth 1 ! -name 'static' ! -name 'staticfiles' ! -name 'passenger_wsgi.py' ! -name '.htaccess' ! -name 'stderr.log' -exec rm -rf -- {} +

git clone https://github.com/muhammadhamoud/barmha-backend.git

shopt -s dotglob nullglob && mv barmha-backend/* . && rm -rf barmha-backend


<!-- one line -->
find . -mindepth 1 -maxdepth 1 ! -name 'static' ! -name 'staticfiles' ! -name 'passenger_wsgi.py' ! -name '.htaccess' ! -name 'stderr.log' -exec rm -rf -- {} + && git clone https://github.com/muhammadhamoud/barmha-backend.git barmha-backend && shopt -s dotglob nullglob && mv barmha-backend/* . && rm -rf barmha-backend


find . -mindepth 1 -maxdepth 1 \
  ! -name 'static' \
  ! -name 'staticfiles' \
  ! -name 'passenger_wsgi.py' \
  ! -name '.htaccess' \
  ! -name 'stderr.log' \
  ! -name '.env' \
  ! -name 'media' \
  ! -name 'logs' \
  -exec rm -rf -- {} + \
&& git clone --depth=1 --config pack.threads=1 https://github.com/muhammadhamoud/barmha-backend.git

barmha-backend \
&& shopt -s dotglob nullglob \
&& mv barmha-backend/* . \
&& rm -rf barmha-backend



find . -mindepth 1 -maxdepth 1 \
  ! -name 'static' \
  ! -name 'staticfiles' \
  ! -name 'passenger_wsgi.py' \
  ! -name '.htaccess' \
  ! -name 'stderr.log' \
  ! -name '.env' \
  ! -name 'media' \
  ! -name 'logs' \
  -exec rm -rf -- {} + \
&& git clone --depth=1 --config pack.threads=1 https://github.com/muhammadhamoud/barmha-backend.git barmha_backend



find . -mindepth 1 -maxdepth 1 ! -name 'static' ! -name 'staticfiles' ! -name 'passenger_wsgi.py' ! -name '.htaccess' ! -name 'stderr.log' ! -name '.env' ! -name 'media' ! -name 'logs' -exec rm -rf -- {} +
git clone --depth=1 --config pack.threads=1 https://github.com/muhammadhamoud/barmha-backend.git barmha-backend
shopt -s dotglob nullglob && mv barmha-backend/* . && rm -rf barmha-backend


cd /home/hamoudsc/barmha.com
/home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config status > /dev/null 2>&1 || nohup /home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config worker --loglevel=info --pool=solo --concurrency=1 --without-gossip --without-mingle --without-heartbeat >> /home/hamoudsc/logs/celery-worker.log 2>&1 &
tail -f /home/hamoudsc/logs/celery-worker.log


pkill -f 'celery -A config worker'
pkill -f 'celery -A config beat'
ps aux | grep '[c]elery'

source /home/hamoudsc/virtualenv/barmha.com/3.12/bin/activate && cd /home/hamoudsc/barmha.com && python manage.py shell -c "from django.core.cache import cache; cache.clear()"



set PYTHONUTF8=1
python manage.py dumpdata --indent 2 -o data.json


set PYTHONUTF8=1 && python manage.py dumpdata ^
  --exclude contenttypes ^
  --exclude auth.permission ^
  --exclude admin.logentry ^
  --exclude sessions.session ^
  --indent 2 ^
  -o data.json


python manage.py loaddata data.json

<!-- RADIS -->


cd /home/hamoudsc/barmha.com && /home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config status > /dev/null 2>&1 || nohup /home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config worker --loglevel=info >> /home/hamoudsc/logs/celery-worker.log 2>&1 &


cd /home/hamoudsc/barmha.com && nohup /home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config beat --loglevel=info >> /home/hamoudsc/logs/celery-beat.log 2>&1 || true






Verify Redis from cPanel Terminal:

cd /home/hamoudsc/barmha.com && DJANGO_SETTINGS_MODULE=config.settings.production /home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config status > /dev/null 2>&1 || nohup /home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config worker --loglevel=info >> /home/hamoudsc/logs/celery-worker.log 2>&1 &

cd /home/hamoudsc/barmha.com && DJANGO_SETTINGS_MODULE=config.settings.production /home/hamoudsc/virtualenv/barmha.com/3.12/bin/celery -A config beat --loglevel=info >> /home/hamoudsc/logs/celery-beat.log 2>&1 || true




redis-cli -p 37433 -a your_password ping
# → PONG
python manage.py shell -c "from django.core.cache import cache; cache.set('test', 1); print(cache.get('test'))"
# → 1

python manage.py shell -c "
from django_redis import get_redis_connection 
r = get_redis_connection('default') 
print(r.ping())"


  It works automatically — no setup command needed. Once .env is updated and the app is restarted, Django connects to Redis on startup.

3 ways to verify the connection:

1. Redis CLI ping (quickest — from cPanel Terminal):


redis-cli -p 37433 -a your_password ping
Should reply: PONG

2. Django shell (confirms Django itself is connected):


python manage.py shell
Then type:


from django.core.cache import cache
cache.set('test', 'works', 30)
cache.get('test')          # → 'works'  ✅  connected to Redis
                           # → None     ❌  still using local cache
3. Check via Redis CLI what Django wrote:
After running the shell test above, in a second terminal:


redis-cli -p 37433 -a your_password keys "*barmha*"
You should see the key barmha:1:test — the barmha prefix we set in KEY_PREFIX.

If Django can't reach Redis (wrong password, wrong port), the IGNORE_EXCEPTIONS: True setting we added means the site keeps working — it silently falls back to the local in-memory cache instead of crashing. So a failed connection won't break the site, but OTP codes will go back to being per-worker. That's why step 2 (the shell test) is the most important check.



# Run once to test
celery -A config worker --loglevel=info

# Run beat scheduler (for the daily/hourly schedules)
celery -A config beat --loglevel=info
To keep Celery running permanently on cPanel, go to Cron Jobs and add:


/path/to/venv/bin/celery -A config worker --detach