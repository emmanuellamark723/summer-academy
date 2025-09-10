import multiprocessing

def slave_process(numbers, output_queue):
    """
    Simulates a 'slave' process that squares numbers and puts them in a queue.
    """
    squared_numbers = [num * num for num in numbers]
    output_queue.put(squared_numbers)
    print(f"Slave processed: {numbers} -> {squared_numbers}")

def master_process(data_to_process, num_slaves=2):
    """
    Simulates a 'master' process that distributes tasks and collects results.
    """
    print("Master: Starting processing...")
    output_queue = multiprocessing.Queue()
    processes = []
    chunk_size = len(data_to_process) // num_slaves

    # Distribute data to 'slaves'
    for i in range(num_slaves):
        start_index = i * chunk_size
        end_index = (i + 1) * chunk_size if i < num_slaves - 1 else len(data_to_process)
        slave_data = data_to_process[start_index:end_index]
        p = multiprocessing.Process(target=slave_process, args=(slave_data, output_queue))
        processes.append(p)
        p.start()

    # Collect results from 'slaves'
    all_results = []
    for _ in range(num_slaves):
        results = output_queue.get()
        all_results.extend(results)

    # Wait for all slave processes to finish
    for p in processes:
        p.join()

    print(f"Master: All results collected: {all_results}")
    return all_results

if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    final_squared_numbers = master_process(data, num_slaves=3)
    print(f"Final combined results: {final_squared_numbers}")