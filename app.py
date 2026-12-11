import gradio as gr

# priority: ask user to input numbers from 1 to 10 for relative weight and fragility (1 is lowest)

def merge_sort(arr):
    div_point = len(arr)//2
    left = arr[:div_point]
    right = arr[div_point:]

    merge_sort(left)
    merge_sort(right)

    i = j = k = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
            k += 1

    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1


def move_in_priority(weight, fragility):
    priority = weight * fragility
    
    arr = []
    arr.append(priority)

    merge_sort(arr)

    return "this box has a priority value of " + priority

interface = gr.Interface(
    fn = move_in_priority,
    inputs = ["text", gr.Slider(0,10,label = "weight"), gr.Slider(0,10,label = "fragility")],
    outputs = gr.Textbox(label="Result"),
)

if __name__ == "__main__":
    interface.launch(share=True)