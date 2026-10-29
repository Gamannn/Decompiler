# Palkeoramix decompiler. 

def storage:
  beneficiaryAddress is address at storage 0
  amountContributedForBlueTeam is uint256 at storage 1
  amountContributedForRedTeam is uint256 at storage 2

def amountContributedForBlueTeam(): # not payable
  return amountContributedForBlueTeam

def beneficiary(): # not payable
  return beneficiaryAddress

def amountContributedForRedTeam(): # not payable
  return amountContributedForRedTeam

#
#  Regular functions
#

def contributeRed() payable: 
  amountContributedForRedTeam += call.value

def contributeBlue() payable: 
  amountContributedForBlueTeam += call.value

def _fallback(?) payable: # default function
  if call.value % 2:
      amountContributedForBlueTeam += call.value
  else:
      amountContributedForRedTeam += call.value

def whoIsWinning(): # not payable
  if amountContributedForBlueTeam > amountContributedForRedTeam:
      return 1
  if amountContributedForBlueTeam >= amountContributedForRedTeam:
      return 0
  return 2

def claimDonation(): # not payable
  call beneficiaryAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]


