def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    # Write code here
    arr=[]
    for i in range(len(values)-window_size+1):
        total=0
        for j in range(window_size):
            total += values[i+j]
        arr.append(total/window_size)
    return arr