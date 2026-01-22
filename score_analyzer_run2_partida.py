import score_analyzer_functions2_partida

students=int(input("How many students are in your class:"))

for i in range(students):
    stuName=input("What is your students name:")
    numGrade=int(input(f"What is {stuName} number grade:"))
    stu_record=score_analyzer_functions2_partida.record_builder(stuName,numGrade,score_analyzer_functions2_partida.grade_analyze(numGrade))
    print(stu_record)