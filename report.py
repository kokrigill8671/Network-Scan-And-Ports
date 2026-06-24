from datetime import datetime

with open("report.txt","w") as f:

    f.write("Network Scan Report\n")
    f.write(str(datetime.now()))