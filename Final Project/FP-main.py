# Final Project
# Build a Banking Application that allows a user to:
# 1. View Balance
# 2. Deposit Funds
# 3. Withdraw Funds 
# 4. View Transaction History 
# 5. Exit  

# Create function to allow user to view menu 
def menu():

	# Prompt the user to enter a menu input option and store in variable 'choice'
	choice = int(input("\nPlease select one of the following menu options: " +
				"\n1. Account Balance" +
				"\n2. Deposit" + 
				"\n3. Withdraw" +
				"\n4. View Transaction History" + 
				"\n5. Exit\n"))

	# Return the user's menu selection to calling function 
	return choice

# Create function to view balance
def view_balance(account_balance):

	# Display current account balance back to user 
	print(f"\nAccount Balance: ${account_balance:.2f}")

# Create function to deposit funds 
def deposit_funds(account_balance, transaction_history):

	# Prompt the user to enter how much they wish to deposit
	deposited_amount = float(input("\nHow much would you like to deposit?: $"))

	# A deposit amount of $0 or less is an invalid deposit amount 
	if (deposited_amount <= 0):
		# If so, display back to user that the deposited amount needs to be greater than 0
		print("The deposited amount needs to be greater than $0")
		# Return the current account balance 
		return account_balance
	# If user-specified deposited amount is greater than $0
	else:
		# Calculate new account balance 
		total = account_balance + deposited_amount
		# Record the transaction history to the transaction_history list 
		transaction_history.append(f"Deposit: ${deposited_amount:.2f} | Balance: ${total:.2f}")

	# Return the updated account balance back to main() 
	return total

# Create function to withdraw funds
def withdraw_funds(account_balance, transaction_history):

	# Prompt the user to enter how much they wish to to withdraw 
	withdrawal_amount = float(input("\nHow much would you like to withdraw?: $"))

	# A withdrawal amount of $0 or less is invalid 
	if (withdrawal_amount <= 0):
		# Display back to user that the requested withdrawal amount needs to be greater than $0 
		print("The withdrawal amount needs to be greater than $0")
		# Return the current account balance back to user 
		return account_balance
	# If user-specified withdrawal amount exceeds their current account balance .. 
	elif (withdrawal_amount > account_balance):
		# Let end-user know that they don't have sufficient funds to make this withdrawal 
		print("You do not have sufficient funds to make this withdrawal")
		# Return the current account balance back to user 
		return account_balance
	# If withdrawal amount is > 0 and less than current account balance 
	else:
		# Calculate new account balance 
		total = account_balance - withdrawal_amount
		# Add the withdrawal action to the transaction_history list 
		transaction_history.append(f"Withdrawal: ${withdrawal_amount:.2f} | Balance: ${total:.2f}")

	# Return updated account balance to main()
	return total 

# Create function to display transaction history back to user 
def view_transactions(transaction_history):

	# Display Transaction History header 
	print("\nBank of Charlie -- Transaction History")
	# Create a new line 
	print()

	# "if transaction_history" determines whether the list is populated 
	if transaction_history:
		# If so, loop through the list and print each item back to the user 
		for item in transaction_history:
			print(item)
	# If the transaction_history list is empty ... 
	else:
		# Display back to user that there are no transaction history items available 
		print("No transactions available")

# Create function to save transaction_history list to a .txt file 
def save_transactions(transaction_history, account_balance):

	# Open file titled 'transaction_history.txt' in write mode 
	with open("transaction_history.txt", "w") as file: 

		# Write application header to the file 
		file.write("BANK OF CHARLIE\n")
		# Write a visual separator 
		file.write("===============\n\n")
		# Write another header that denotes actual transaction history 
		file.write("Transaction History:\n\n")

		# If 'transaction_history' list is populated 
		if transaction_history:
			# Loop through the list and ... 
			for item in transaction_history:
				# Write the list object into the file 
				file.write(item + "\n")
		# If 'transaction_history' is not populated 
		else:
			# Display back to user that no transaction history is available 
			file.write("No transactions available\n")

		# Write the final account balance to the file 
		file.write(f"\nAccount Balance: ${account_balance:.2f}")

# Create main() function 
def main(): 

	# Declare account balance variable and initialize to 0
	account_balance = 0

	# Initialize an empty list variable to store transaction history 
	transaction_history = []

	# Call menu() function and store user selection in variable choice 
	choice = menu()

	# Create a while loop to continue until the user exits 
	while (choice != 5):

		# If user selects option 1, 
		if (choice == 1):
			# Call corresponding view_balance function to return the current account balance 
			view_balance(account_balance)
		# If user selects option 2, 
		elif (choice == 2):
			# Call corresponding deposit_funds function and store in account_balance 
			# variable as it would update the current account_balance after the deposit action 
			account_balance = deposit_funds(account_balance, transaction_history)
		# If user selects option 3, 
		elif (choice == 3):
			# Call corresponding withdraw_funds function and store in account_balance variable
			# to update the new account_balance value after the withdrawal function 
			account_balance = withdraw_funds(account_balance, transaction_history)
		# If user selects option 4, 
		elif (choice == 4):
			# Call the view_transactions() function to display back to user
			# each action they committed this session 
			view_transactions(transaction_history)
		# If user selects an option < 1 and > 5, let user know 
		# they input an invalid menu option 
		else:
			print("\nInvalid menu selection. Please select an option between 1 and 5: ")

		# Display the menu again 
		choice = menu()

	# Upon program termination (user selects option 5), 
	# write each transaction / action committed into the trasnaction_history.txt 
	# by calling the corresponding save_transactions function 
	save_transactions(transaction_history, account_balance)

	# Display final message to user indicating session termination 
	print("\nThank you for visiting the Bank of Charlie!")

# Call main() function
if __name__ == "__main__":
	main()
