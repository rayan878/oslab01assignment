class Process:
    def __init__(self, pid, at, bt):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.ct = 0
        self.tat = 0
        self.wt = 0


def take_input():
    processes = []
    n = int(input("Enter number of processes: "))

    for i in range(n):
        pid = f"P{i+1}"
        at = int(input(f"Enter Arrival Time for {pid}: "))
        bt = int(input(f"Enter Burst Time for {pid}: "))
        processes.append(Process(pid, at, bt))

    return processes


def display(processes):
    print("\nPID\tAT\tBT")
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}")



def fcfs(processes):
    processes.sort(key=lambda x: x.at)

    time = 0
    for p in processes:
        if time < p.at:
            time = p.at   # CPU idle case

        time += p.bt
        p.ct = time
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt

    print("\n--- FCFS Result ---")
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    total_wt = total_tat = 0
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")
        total_wt += p.wt
        total_tat += p.tat

    print("\nAverage WT:", total_wt / len(processes))
    print("Average TAT:", total_tat / len(processes))        


def sjf(processes):
    completed = []
    time = 0
    processes.sort(key=lambda x: x.at)

    while processes:
        ready = [p for p in processes if p.at <= time]

        if not ready:
            time += 1
            continue

        ready.sort(key=lambda x: x.bt)
        p = ready[0]

        time += p.bt
        p.ct = time
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt

        completed.append(p)
        processes.remove(p)

    print("\n--- SJF Result ---")
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    total_wt = total_tat = 0
    for p in completed:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")
        total_wt += p.wt
        total_tat += p.tat

    print("\nAverage WT:", total_wt / len(completed))
    print("Average TAT:", total_tat / len(completed))    

if __name__ == "__main__":
    processes = take_input()
    display(processes)

    fcfs_processes = [Process(p.pid, p.at, p.bt) for p in processes]
    sjf_processes = [Process(p.pid, p.at, p.bt) for p in processes]

    fcfs(fcfs_processes)
    sjf(sjf_processes)    