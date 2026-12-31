from tkinter import *
import datetime

def date_time():
    time = datetime.datetime.now()
    hour = time.strftime("%I")
    minu = time.strftime("%M")
    sec = time.strftime("%S")
    am_pm = time.strftime("%p")
    date = time.strftime("%d")
    month = time.strftime("%m")
    year = time.strftime("%y")
    day = time.strftime("%a")

    lab_hr.config(text=hour)
    lab_min.config(text=minu)
    lab_sec.config(text=sec)
    lab_am_pm.config(text=am_pm)
    lab_date.config(text=date)
    lab_mon.config(text=month)
    lab_year.config(text=year)
    lab_day.config(text=day)
    lab_hr.after(200,date_time)




clock = Tk()
clock.title("         **** Digital Clock ****")
clock.geometry("1000x500")
clock.configure(bg="#9E7EB5")

lab_dc = Label(clock,text="Digital Clock",font=("Times New Roman",20,"bold"),bg="#9E7EB5",fg="Black")
lab_dc.place(x=400,y=5,height= 35,width=200)

                             # **** Time ****
#### Hour

lab_hr = Label(clock, text="00",font=("Times New Roman",60,"bold"),bg="#4C2365",fg="white")
lab_hr.place(x=120,y=50,height=110,width=100)

lab_hr_txt = Label(clock, text="Hour",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_hr_txt.place(x=120,y=190,height=40,width=100)

#### Min.

lab_min = Label(clock, text="00",font=("Times New Roman",60,"bold"),bg="#4C2365",fg="white")
lab_min.place(x=340,y=50,height=110,width=100)

lab_min_txt = Label(clock, text="Min.",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_min_txt.place(x=340,y=190,height=40,width=100)

#### Sec.

lab_sec = Label(clock, text="00",font=("Times New Roman",60,"bold"),bg="#4C2365",fg="white")
lab_sec.place(x=560,y=50,height=110,width=100)

lab_sec_txt = Label(clock, text="Sec.",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_sec_txt.place(x=560,y=190,height=40,width=100)

#### AM/PM

lab_am_pm = Label(clock, text="00",font=("Times New Roman",46,"bold"),bg="#4C2365",fg="white")
lab_am_pm.place(x=780,y=50,height=110,width=100)

lab_am_pm_txt = Label(clock, text="AM/PM",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_am_pm_txt.place(x=780,y=190,height=40,width=100)

                         # **** Date ****
#### Date

lab_date = Label(clock, text="00",font=("Times New Roman",60,"bold"),bg="#4C2365",fg="white")
lab_date.place(x=120,y=270,height=110,width=100)

lab_date_txt = Label(clock, text="Date",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_date_txt.place(x=120,y=410,height=40,width=100)

#### Month

lab_mon = Label(clock, text="00",font=("Times New Roman",60,"bold"),bg="#4C2365",fg="white")
lab_mon.place(x=340,y=270,height=110,width=100)

lab_mon_txt = Label(clock, text="Month",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_mon_txt.place(x=340,y=410,height=40,width=100)

#### Year

lab_year = Label(clock, text="00",font=("Times New Roman",60,"bold"),bg="#4C2365",fg="white")
lab_year.place(x=560,y=270,height=110,width=100)

lab_year_txt = Label(clock, text="Year",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_year_txt.place(x=560,y=410,height=40,width=100)

#### Day

lab_day = Label(clock, text="00",font=("Times New Roman",35,"bold"),bg="#4C2365",fg="white")
lab_day.place(x=780,y=270,height=110,width=100)

lab_day_txt = Label(clock, text="Day",font=("Times New Roman",20,"bold"),bg="#4C2365",fg="white")
lab_day_txt.place(x=780,y=410,height=40,width=100)


date_time()

clock.mainloop()

