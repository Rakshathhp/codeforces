from datetime import datetime
s=input()
t=input()
sh,sm=map(int,s.split(":"))
th,tm=map(int,t.split(":"))
total_min=(sh*60+sm)-(th*60+tm)
total_min %=1440
print(f"{total_min//60:02d}:{total_min % 60:02d}")