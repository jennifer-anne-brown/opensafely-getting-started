import pandas as pd

data = pd.read_csv("output/dataset.csv.gz")

fig = data.patient_id.plot.hist().get_figure()
fig.savefig("output/report_patientid_py.png")