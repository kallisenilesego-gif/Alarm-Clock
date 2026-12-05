<<<<<<< HEAD
import datetime
import time
import pygame
def set_alarm(alarm_time, alarm_message):
  print(f"Alarm set for {alarm_time}")
  sound_file = "my_music.mp3"
  
  current_time = 0;
  while alarm_time != current_time:
    current_time = datetime.datetime.now()
    current_time = current_time.strftime("%H:%M:%S")
    print(f"\r{current_time}", end = "") #\r - carriage return, end = "" - to avoid going to next line rather than replacing the line
    time.sleep(1)
  print(f"\n{alarm_message}") #\n - new line
  pygame.mixer.init(); #init - initialize
  pygame.mixer.music.load(sound_file)
  pygame.mixer.music.play()

  while pygame.mixer.music.get_busy():
    time.sleep(1)

if __name__ == "__main__":
   alarm_time = input("Enter the alarm time in HH:MM:SS format: ")
   alarm_message = input("Enter the alarm message(e.g. WAKE UP!): ")
=======
import datetime
import time
import pygame
def set_alarm(alarm_time, alarm_message):
  print(f"Alarm set for {alarm_time}")
  sound_file = "my_music.mp3"
  
  current_time = 0;
  while alarm_time != current_time:
    current_time = datetime.datetime.now()
    current_time = current_time.strftime("%H:%M:%S")
    print(f"\r{current_time}", end = "") #\r - carriage return, end = "" - to avoid going to next line rather than replacing the line
    time.sleep(1)
  print(f"\n{alarm_message}") #\n - new line
  pygame.mixer.init(); #init - initialize
  pygame.mixer.music.load(sound_file)
  pygame.mixer.music.play()

  while pygame.mixer.music.get_busy():
    time.sleep(1)

if __name__ == "__main__":
   alarm_time = input("Enter the alarm time in HH:MM:SS format: ")
   alarm_message = input("Enter the alarm message(e.g. WAKE UP!): ")
>>>>>>> 4d0c8e9d0fbe139d08eeb792cd07ce495df9acf3
   set_alarm(alarm_time, alarm_message)