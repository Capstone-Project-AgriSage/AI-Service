"""Run once with the real weights: sha256, load, one prediction on a synthetic image, CPU latency."""
import io, sys, time, statistics
from PIL import Image
from app.model import Classifier
c = Classifier()
b = io.BytesIO(); Image.new("RGB", (640, 480), (60, 120, 50)).save(b, "JPEG")
c.predict(b.getvalue())
ts = []
for _ in range(10):
    t = time.perf_counter(); c.predict(b.getvalue()); ts.append((time.perf_counter() - t) * 1000)
print("ok | stub:", c.stub, "| median ms:", round(statistics.median(ts)), "| max ms:", round(max(ts)))
