# 06 — Database Choice, Caching & Backup Safety

## 1. Day-1 Database Rule + Polyglot Matrix
**Start Day 1 with PostgreSQL alone.** Add specialized engines only when profiling proves PostgreSQL is bottlenecked on that exact access pattern.

| Workload | Engine | Why |
|---|---|---|
| Payments / relational / financial | **PostgreSQL** | ACID transactions; automatic rollback on mid-flight crash |
| Ephemeral OTPs, sessions, rate-limit counters | **Redis** | In-memory RAM + native TTL auto-expiration (`EX`) |
| Typo-tolerant product/catalog search | **Elasticsearch** | Inverted index + fuzzy matching (after `pg_trgm` / `ILIKE` hits limits) |
| High-throughput append-only chat writes | **Cassandra** | Horizontal partition writes without scanning prior history |
| 100M+ row OLAP aggregations | **ClickHouse** | Columnar storage reads only requested columns |

## 2. Redis vs Memcached Decision Rule
- **Choose Redis** when you need partial in-place updates (`HSET`, `ZADD`, `LPUSH`) or in-cache ranking/range lookups (e.g., `ZREVRANGE leaderboard 0 9 WITHSCORES` in `O(log N + K)`).
- **Choose Memcached** only for opaque, write-whole/read-whole immutable blobs (rendered HTML fragments, static API snapshots) needing multi-threaded CPU core scaling.
- **Anti-pattern:** Never store mutable 10,000-item leaderboards as one serialized blob in Memcached, or pull 10,000 separate keys into app RAM to sort.

## 3. Cache-Aside + Invalidation + Stampede Protection
At viral spikes (`100k` concurrent users), raw disk queries (`~67ms`) collapse the DB; RAM cache hits return `<1ms`.
1. **Read path:** `GET key` -> return hit immediately; on miss, acquire per-key **singleflight lock** (`SET lock:<key> 1 NX PX 5000`), double-check cache, query DB **once**, write `SET key val EX <ttlSeconds>`, release lock, serve all coalesced callers.
2. **Write-time invalidation (never rely on TTL alone for money/stock/auth):**
   ```sql
   UPDATE products SET stock = 0 WHERE id = 42;
   ```
   ```js
   await redis.del('product:42');
   ```
3. **Price rule:** *"Frequent reads from cache; money/checkout reads from authoritative DB."*

## 4. AI Agent Database Isolation & 3-Rule Backup Safety
Never give an AI coding agent direct write/delete access to a live production DB (`"clean up"` can wipe 5,000 users to 0).
1. **Off-site daily backups:** Automated daily snapshots/logical dumps replicated to a *separate* account, bucket, or region with immutability/object-lock (never inside the same DB cluster).
2. **Tested restores:** Regularly run scheduled restore drills into a fresh test environment. An untested backup is not a backup.
3. **Copy-only for AI:** Expose only `DEV_DATABASE_URL`, ephemeral branch clones, or read-only replicas to AI agents/MCP tools.

## 5. Zero-Downtime Migrations (Expand-Contract)
Never drop or rename a live production column in one step. Always execute:
1. **Expand:** Add new nullable column / table.
2. **Dual-write & backfill:** Write to both, backfill historical rows safely.
3. **Switch reads:** Deploy code reading the new column.
4. **Contract:** Drop old column only after old code instances are fully retired.
