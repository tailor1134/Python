from datetime import datetime
with open("demo.txt","w") as file:
    timestamp = datetime.now()
    file.write (f"log created on[timestamp]\n")
    print("log file created successfully")
    
    def add_logs():
        events=[
            "user logged in",
            "user viewed logging page",
            "user logged out",
            "system backup completed"
        ]
        with open("demo.txt","a")as file:
            for event in events:
             timestamp = datetime.now()
             file.write(f"{event}-{timestamp}\n")
             print(f"Log entry added: {events}")
    print("2. five log entries added")
    add_logs()        
            