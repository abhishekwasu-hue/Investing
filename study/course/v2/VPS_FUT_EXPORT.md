# VPS: copy the collected FUT/index 5M volume into trade-data (read-only on the bot)

Run once after 16:15 IST, when the 16:10 collector has run. The block only copies files; it never touches the bot's data, settings, .env, cron or services.

```bash
cd /root && TS=$(TZ=Asia/Kolkata date +%Y-%m-%d_%H%M) && D=/root/trade-data && OUT=$D/futures_volume/vps_$TS && \
git -C $D checkout -q main && git -C $D pull -q --ff-only origin main && mkdir -p $OUT && \
cp -p /root/Trade/data/oe_futures_5min_*.parquet /root/Trade/data/oe_index_5min_*.parquet $OUT/ && \
python3 -c "
import pandas as pd,glob
for f in sorted(glob.glob('$OUT/*.parquet')):
    d=pd.read_parquet(f); t=pd.to_datetime(d['timestamp'])
    print(f.split('/')[-1], len(d), t.min(), t.max(), t.dt.date.nunique(), 'days')
" && git -C $D add --ignore-removal futures_volume/vps_$TS && \
git -C $D -c user.name=vps-data-export -c user.email=vps-data-export@users.noreply.github.com commit -qm "futures_volume: VPS collector copy $TS" && \
git -C $D push -q origin HEAD:main && echo "✅ pushed futures_volume/vps_$TS"
```

If the push is rejected, do NOT re-run. Paste the printed lines to Claude.
