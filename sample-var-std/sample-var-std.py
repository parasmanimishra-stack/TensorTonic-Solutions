import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    sample_mean = np.mean(x)

    arr = np.asarray(x, dtype='float')

    centered = arr - sample_mean
    camp_var = np.sum(centered**2)/(len(x)-1)

    st_dv = np.sqrt(camp_var)

    return {"variance": camp_var , "standard_deviation": st_dv}

    
    
    