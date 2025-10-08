def index_of(grades, ID): #grades = [['222','B'], ['111','A'], ['444','D'], ['33','C+']]
    for i in range(len(grades)) :
        if (ID==grades[i][0]) :
            return i
        
    return -1

def upgrade(grades, IDs):
    grades.sort()
    for i in range(len(grades)) :
        for j in range(len(grades)):
            if (IDs[i]==grades[j][0]) :
                if grades[j][1]=="A" :
                    grades[j][1]="A"
                elif grades[j][1]=="B+" :
                    grades[j][1]="A"
                elif grades[j][1]=="B" :
                    grades[j][1]="B+"
                elif grades[j][1]=="C+" :
                    grades[j][1]="B"
                elif grades[j][1]=="C" :
                    grades[j][1]="C+"
                elif grades[j][1]=="D+" :
                    grades[j][1]="C"
                elif grades[j][1]=="D" :
                    grades[j][1]="D+"
                elif grades[j][1]=="F" :
                    grades[j][1]="D"

exec(input())
exec(input())
exec(input())
