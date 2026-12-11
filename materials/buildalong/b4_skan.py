"""Builder session 4: encode and decode a SKAN conversion value. A conversion value is 6 bits, so 0 to 63.
The schema below is CONSTRUCTED for Kettle & Co (it is not an AppsFlyer default):
  bits 0-2  revenue bucket in the first window (8 buckets, GBP)
  bit  3    af_complete_registration happened
  bit  4    af_start_trial happened
  bit  5    af_subscribe happened"""
import sys
BUCKETS = [0, 0.01, 5, 10, 20, 35, 60, 100]     # lower bounds in GBP: bucket i means revenue >= BUCKETS[i]
LABELS = ["no revenue", "under 5", "5 to under 10", "10 to under 20", "20 to under 35", "35 to under 60", "60 to under 100", "100 or more"]
def bucket(rev):
    b = 0
    for i, lo in enumerate(BUCKETS):
        if rev >= lo: b = i
    return b
def encode(rev, registered, trial, subscribed):
    return bucket(rev) | (registered << 3) | (trial << 4) | (subscribed << 5)
def decode(cv):
    return dict(revenue=LABELS[cv & 7], registered=bool(cv >> 3 & 1), trial=bool(cv >> 4 & 1), subscribed=bool(cv >> 5 & 1))
print("# b4 - a 6-bit conversion value schema, encoded and decoded; python %s" % sys.version.split()[0])
print("\n-- 1. Four Kettle & Co users (constructed)")
users = [("opened the app, nothing else", 0, 0, 0, 0), ("registered, no purchase", 0, 1, 0, 0),
         ("registered, bought an 18.00 basket", 18.0, 1, 0, 0), ("registered, started a trial, subscribed at 14.00 and bought 24.00", 38.0, 1, 1, 1)]
for name, rev, r, t, s in users:
    cv = encode(rev, r, t, s)
    print("%-68s -> value %2d = binary %s" % (name, cv, format(cv, "06b")))
print("\n-- 2. Decoding what a postback can say")
for cv in (0, 8, 11, 61, 63):
    print("value %2d = %s -> %s" % (cv, format(cv, "06b"), decode(cv)))
print("\n-- 3. What the schema cannot say")
print("distinct values available: %d" % 2 ** 6)
print("revenue 20.00 and revenue 34.99 both land in bucket %d and %d: the postback cannot tell them apart" % (bucket(20.0), bucket(34.99)))
print("no user id, no order id, no timestamp of the purchase: the value is all there is")
all_ok = all(decode(encode(BUCKETS[b], r, t, s)) == dict(revenue=LABELS[b], registered=bool(r), trial=bool(t), subscribed=bool(s))
             for b in range(8) for r in (0, 1) for t in (0, 1) for s in (0, 1))
print("round trip over all 64 values: %s" % ("ok" if all_ok else "FAILED"))
