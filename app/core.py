import sqlite3
from datetime import date,timedelta
def growth_level(total):
    return "seed" if total<3 else "sprout" if total<7 else "bloom" if total<21 else "tree"
class Garden:
    def __init__(self,path=":memory:"):
        self.db=sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS habits(id INTEGER PRIMARY KEY,name TEXT UNIQUE)")
        self.db.execute("CREATE TABLE IF NOT EXISTS checkins(habit_id INT,day TEXT,UNIQUE(habit_id,day))")
    def add_habit(self,name):
        cur=self.db.execute("INSERT OR IGNORE INTO habits(name) VALUES(?)",(name,));self.db.commit()
        return self.db.execute("SELECT id FROM habits WHERE name=?",(name,)).fetchone()[0]
    def checkin(self,habit_id,day=None):
        day=(day or date.today()).isoformat() if not isinstance(day,str) else day
        self.db.execute("INSERT OR IGNORE INTO checkins VALUES(?,?)",(habit_id,day));self.db.commit()
    def streak(self,habit_id,today=None):
        days={r[0] for r in self.db.execute("SELECT day FROM checkins WHERE habit_id=?",(habit_id,))}
        d=today or date.today();n=0
        while d.isoformat() in days: n+=1;d-=timedelta(days=1)
        return n
    def summary(self,habit_id,today=None):
        total=self.db.execute("SELECT COUNT(*) FROM checkins WHERE habit_id=?",(habit_id,)).fetchone()[0]
        return {"total_checkins":total,"streak":self.streak(habit_id,today),"growth":growth_level(total)}
