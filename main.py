import pandas
import random
import datetime as dt
import smtplib
import os

MY_EMAIL = os.environ.get("MY_EMAIL")
PASSWORD  = os.environ.get("MY_PASSWORD")

data = pandas.read_csv("birthdays.csv")
records = data.to_dict(orient="records")

time = dt.datetime.now()

date = time.date
month = time.month
day = time.day

for record in records:
    if day == record["day"] and month == record["month"]:

        num = random.randint(1,3)
        with open(f"letter_templates/letter_{num}.txt", "r") as letter:
            text = letter.read().replace("[NAME]", record["name"])

        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=PASSWORD)
            connection.sendmail(from_addr=MY_EMAIL,
                                to_addrs=record["email"],
                                msg=f"Subject:Happy Birthday\n\n{text}")
