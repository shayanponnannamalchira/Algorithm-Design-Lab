# Design and Implement Sum of Subsets using Backtracking

def sum_of_subsets(arr, target):
    # Store all valid subsets
    results = []
    
    # Backtracking function
    def backtrack(index, current_subset, current_sum):
        # Base case: if all elements processed
        if index == len(arr):
            if current_sum == target:
                results.append(current_subset[:])
            return
        
        # Pruning: stop if sum exceeds target
        if current_sum > target:
            return
        
        # Include current element
        current_subset.append(arr[index])
        backtrack(index + 1, current_subset, current_sum + arr[index])
        
        # Exclude current element (backtrack)
        current_subset.pop()
        backtrack(index + 1, current_subset, current_sum)
    
    backtrack(0, [], 0)
    return results


# Main program
if __name__ == "__main__":
    # Get input from user
    print("Enter set elements separated by space:")
    S = list(map(int, input().split()))
    
    print("Enter target sums separated by space:")
    target_sums = list(map(int, input().split()))
    
    print(f"\nSet: {S}\n")
    
    # Process each target sum
    for target_sum in target_sums:
        print(f"Target Sum: {target_sum}")
        
        # Find subsets
        subsets = sum_of_subsets(S, target_sum)
        
        # Display results
        if subsets:
            print(f"Subsets with sum equal to {target_sum}:")
            for subset in subsets:
                print(f"  {subset} -> Sum: {sum(subset)}")
        else:
            print(f"No subset found with sum equal to {target_sum}")
        
        print(f"Total subsets found: {len(subsets)}\n")