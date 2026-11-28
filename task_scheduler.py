import heapq

class TaskScheduler:
    def __init__(self):
        self.heap=[]

    def add_task(self,priority,s:str)->tuple:
        heapq.heappush(self.heap,(priority,s))
        print("Current Ledger:",self.heap)

    def execute_task(self):
        if self.heap:
            task=heapq.heappop(self.heap)
            print("Task Executed:",task)
            print("Updated Ledger:",self.heap)
        else:
            print("Heap Empty")

def main():
    obj=TaskScheduler()
    obj.heap=obj.add_task(5,"Cleaning")
    obj.heap=obj.add_task(4,"Shopping")
    obj.heap=obj.add_task(1,"Studying")
    obj.execute_task()
    obj.heap=obj.add_task(3,"Revision")
    obj.heap=obj.add_task(2,"Practice")


if __name__=="__main__":
    main()
