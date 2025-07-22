def solution(jobs):
    jobs.sort()
    num_jobs = len(jobs)
    current_time = 0
    total_time = 0
    
    while jobs: # 작업을 다 수행할때까지 반복
        available_jobs = [job for job in jobs if job[0] <= current_time] # 현재시간을 기준으로 수행이 가능한 작업 필터링. 현재시간보다 요청시간이 더 빠른것을 기준
        
        if available_jobs: # 수행가능한 작업이 있다면
            available_jobs.sort(key= lambda x: x[1]) # 작업시간이 짧은 순으로 정렬
            current_job = available_jobs.pop(0) # 현재 수행하는 작업
            current_time += current_job[1] # 작업의 수행시간 만큼 현재시간에 더함.
            total_time += current_time - current_job[0] # 걸린 시간은 현재 시간에서 요청 시간을 뺀것
            jobs.remove(current_job) # 작업 리스트에서 뺌
        else:
            current_time += 1 # 현재시간 기준 수행 가능한 작업이 없다면
            
    return total_time//num_jobs
