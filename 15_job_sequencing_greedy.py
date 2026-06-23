def solve_job_sequencing():
    from tabulate import tabulate
    
    # 1. Get User Input
    try:
        n = int(input("Enter the number of jobs: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return
    
    jobs = []
    print("\nEnter details for each job (ID, Deadline, Profit):")
    for i in range(n):
        print(f"Job {i+1}:")
        job_id = input("  ID: ")
        deadline = int(input("  Deadline: "))
        profit = int(input("  Profit: "))
        jobs.append({'id': job_id, 'deadline': deadline, 'profit': profit})
    
    # 2. Sort jobs based on profit in descending order
    # This is the "greedy" step
    jobs.sort(key=lambda x: x['profit'], reverse=True)
    
    # 3. Find the maximum deadline to define our timeline
    max_deadline = 0
    for job in jobs:
        if job['deadline'] > max_deadline:
            max_deadline = job['deadline']
    
    # 4. Initialize time slots (using -1 to indicate an empty slot)
    # We use size max_deadline + 1 to stay 1-indexed for clarity
    slots = [-1] * (max_deadline + 1)
    
    total_profit = 0
    job_count = 0
    scheduled_jobs = []
    schedule_details = []
    
    # 5. Sequence the jobs
    for job in jobs:
        # Try to fit the job in its latest possible slot (from deadline down to 1)
        for j in range(job['deadline'], 0, -1):
            if j <= max_deadline and slots[j] == -1:
                slots[j] = job['id']
                total_profit += job['profit']
                job_count += 1
                scheduled_jobs.append(job['id'])
                schedule_details.append([job['id'], j, job['profit']])
                break
    
    # 6. Output Results
    print("\n" + "="*60)
    print("JOB SEQUENCING WITH DEADLINES - RESULTS")
    print("="*60)
    
    # Table 1: All Jobs Sorted by Profit
    print("\n📋 ALL JOBS (Sorted by Profit - Descending):")
    job_table = [[j['id'], j['deadline'], j['profit']] for j in jobs]
    print(tabulate(job_table, headers=['Job ID', 'Deadline', 'Profit'], tablefmt='grid'))
    
    # Table 2: Scheduled Jobs with Time Slots
    print("\n✅ OPTIMAL JOB SEQUENCE (Scheduled):")
    print(tabulate(schedule_details, headers=['Job ID', 'Time Slot', 'Profit'], tablefmt='grid'))
    
    # Table 3: Summary
    print("\n📊 SUMMARY:")
    summary_table = [
        ['Total Jobs Scheduled', job_count],
        ['Total Profit Earned', total_profit],
        ['Jobs Rejected', n - job_count]
    ]
    print(tabulate(summary_table, headers=['Metric', 'Value'], tablefmt='grid'))

if __name__ == "__main__":
    solve_job_sequencing()
