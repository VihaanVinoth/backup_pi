import drivers
import time
import datetime
import subprocess

display = drivers.Lcd()
date = datetime.datetime.now()
datex = date.strftime("%d/%m/%y")

timex = time.strftime("%I:%M")

msg = ""

try:
	while True:
		cmd = subprocess.run(["sudo", "systemctl", "status", "nginx"], capture_output=True, text=True)
		result = cmd.stdout
		for ln in result.splitlines():
			if "Active:" in ln:	
				stat = ln[13].strip()
				print(stat)
				if stat == "i":
					msg = "inactive"
				elif stat == "a":
					msg = "active"
		print("Executing Status...")
		display.lcd_display_string(f"{datex} {timex}", 1)
		display.lcd_display_string(f"Nginx:{msg}", 2)
		print(msg)
		time.sleep(5)
		display.lcd_clear()
		time.sleep(0.1)
except KeyboardInterrupt:
	print("Cleaning up!")
	display.lcd_clear()
