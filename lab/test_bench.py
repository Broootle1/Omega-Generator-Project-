import io,csv,bench
def trial(error=False):
    data=io.StringIO()
    w=csv.writer(data);w.writerow(bench.fields)
    for row in bench.plan():
        row[5:9]=[(row[3]*.0001)**.5,(row[4]*.0003)**.5,1.1 if error and row[2]=='both' else 1,.3]
        w.writerow(row)
    data.seek(0)
    return bench.analyze(data)
assert abs(trial()-100)<1e-8
try:trial(True)
except ValueError as e: assert 'Acceleration mismatch' in str(e)
else:raise AssertionError()
