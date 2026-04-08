import math

def binning(values, num_bins):
    """
    Assign each value to an equal-width bin.
    """
    if not values:
        return []
    
    maxi = max(values)
    mini = min(values)
    
    # Edge case: all values same
    if maxi == mini:
        return [0] * len(values)
    
    w = (maxi - mini) / num_bins
    
    ans = []
    for x in values:
        bin_index = int((x - mini) / w)
        
        # Clamp to last bin
        bin_index = min(bin_index, num_bins - 1)
        
        ans.append(bin_index)
    
    return ans