class Solution:
    def dayOfTheWeek(self, day, month, year):
        from datetime import date 
        return date(year,month,day).strftime("%A")
        