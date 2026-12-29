model_raw = input("Enter the model tier(small,medium,forntier): ")

model_clean = model_raw.strip().lower()

# Model Rates (in usd)
small_input = 0.15
small_output = 0.60
medium_input = 2.50
medium_output = 10.00
frontier_input = 5.00
frontier_output = 15.0

if model_clean not in ['small','medium','frontier']:
    print("Invlid Error: Model must be from available tiers (small,medium,frontier).")
else:
    input_tokens = int(input("Enter the Input Token Amount: "))
    output_tokens = int(input("Enter the Output Token Amount: "))
    if (input_tokens > 0) and (input_tokens > 0):
        if model_clean == 'small':
            input_cost = (input_tokens / 1_000_000) * small_input
            output_cost = (output_tokens / 1_000_000) * small_output
            total_usd = input_cost + output_cost
            total_inr = total_usd * 85.0
        elif model_clean == 'medium':
            input_cost = (input_tokens / 1_000_000) * medium_input
            output_cost = (output_tokens / 1_000_000) * medium_output
            total_usd = input_cost + output_cost
            total_inr = total_usd * 85.0
        elif model_clean == 'frontier':
            input_cost = (input_tokens / 1_000_000) * frontier_input 
            output_cost = (output_tokens / 1_000_000) * frontier_output
            total_usd = input_cost + output_cost
            total_inr = total_usd * 85.0

        print(10*'-'+ " Cost Breakdown "+ 10*"-"+"\n")
        print(f"Cost(USD) : {total_usd:.6f}")
        print(f"Cost(INR) : {total_inr:.4f}")

        print("Projected Cost for 10,000 Identical Request")
        print(f"In USD : {10000*total_usd:.4f}")
        print(f"In INR : {10000*total_inr:.4f}")

    else:
        print("Invalid: Input-Output Token count must be Non-negative")

