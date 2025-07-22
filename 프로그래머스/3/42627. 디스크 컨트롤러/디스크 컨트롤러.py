def solution(jobs):
    jobs.sort()
    num_jobs = len(jobs)
    current_time = 0
    total_time = 0
    
    while jobs:
        available_jobs = [job for job in jobs if job[0] <= current_time]
        if available_jobs:
            available_jobs.sort(key= lambda x: x[1])
            current_job = available_jobs.pop(0)
            current_time += current_job[1]
            total_time += current_time - current_job[0]
            jobs.remove(current_job)
        else:
            current_time += 1
    return total_time//num_jobs