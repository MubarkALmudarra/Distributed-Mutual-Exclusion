import time
import threading

class DistributedPrinter:
    def __init__(self):
        # Using a lock (mutex) to implement mutual exclusion protocol
        self.mutex = threading.Lock()

    def request_and_print(self, process_name):
        # Sending a request to access the printer
        print(f"[REQUEST] {process_name} is requesting access to the printer...")
        time.sleep(1) 
        
        # Acquiring the lock (obtaining permission)
        self.mutex.acquire()
        try:
            # Permission granted, starting to print
            print(f">>> [GRANTED] {process_name} obtained permission to print.")
            print(f">>> [PRINTING] {process_name} is currently printing its document...\n")
            time.sleep(2) 
        finally:
            # Releasing the printer for other processes
            print(f"[RELEASED] {process_name} has finished and released the printer.\n")
            print("-" * 50)
            self.mutex.release()

def process_node(printer, process_name):
    printer.request_and_print(process_name)

if __name__ == "__main__":
    print("--- Distributed Mutual Exclusion Printer Simulation ---\n")
    
    shared_printer = DistributedPrinter()
    
    # Creating three processes (P1, P2, P3)
    p1 = threading.Thread(target=process_node, args=(shared_printer, "Process P1"))
    p2 = threading.Thread(target=process_node, args=(shared_printer, "Process P2"))
    p3 = threading.Thread(target=process_node, args=(shared_printer, "Process P3"))
    
    # Starting the processes
    p1.start()
    p2.start()
    p3.start()
    
    # Waiting for all processes to finish
    p1.join()
    p2.join()
    p3.join()
    
    print("All processes successfully completed printing without conflict.")