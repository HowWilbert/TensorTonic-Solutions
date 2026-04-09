import math

def cyclic_encoding(values, period):
    """
    Encode cyclic features as sin/cos pairs.
    """
    # Write code here
    ans = []
    for i in values:
        
        a = ((2*math.pi) * i ) / period
        ans.append([math.sin(a),math.cos(a)])

    return ans