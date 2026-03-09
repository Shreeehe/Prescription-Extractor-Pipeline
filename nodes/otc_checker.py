def otc_checker(state):

    otc_file = "data/otc_list.txt"

    with open(otc_file) as f:
        otc_list = [line.strip().lower() for line in f]

    results = {}

    for med in state["medicines"]:

        name = med["name"].lower()

        if name in otc_list:
            results[name] = "OTC"
        else:
            results[name] = "Prescription Required"

    state["otc_results"] = results

    return state