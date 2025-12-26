
import sqlite3
con=sqlite3.connect("students.db",check_same_thread=False)
con.execute("create table if not exists data(id int, attendance real, marks real, stress real)")

def add_student(i,a,m,s):
    con.execute("insert into data values(?,?,?,?)",(i,a,m,s))
    con.commit()

def get_history(i):
    return con.execute("select attendance,marks,stress from data where id=?",(i,)).fetchall()

def get_all_students():
    return con.execute("select id,avg(attendance),avg(marks),avg(stress) from data group by id").fetchall()
