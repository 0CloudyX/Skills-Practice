def manage_stage_changes(changes):

    stage = []
    cancelled = []

    for i in changes:
        if "Schedule" in i:
            stage.append(i[-1])
        elif "Cancel" in i:
            cancelled.append(stage.pop())
        elif "Reschedule" in i:
            stage.append(cancelled.pop())
        
    return stage

print(manage_stage_changes(["Schedule A", "Schedule B", "Cancel", "Schedule C", "Reschedule", "Schedule D"]))  
print(manage_stage_changes(["Schedule A", "Cancel", "Schedule B", "Cancel", "Reschedule", "Cancel"])) 
print(manage_stage_changes(["Schedule X", "Schedule Y", "Cancel", "Cancel", "Schedule Z"])) 