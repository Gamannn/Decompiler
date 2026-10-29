# Palkeoramix decompiler. 

const version = 1

def storage:
  adminAddress is address at storage 0
  startTime is uint256 at storage 1
  totalDistributed is uint256 at storage 2
  currentBalance is uint256 at storage 3
  tokenRewardAddress is address at storage 4
  creatorAddress is address at storage 5
  ethWalletAddress is address at storage 6
  campaignUrl is array of uint256 at storage 7
  exchangeRate is uint256 at storage 8

def creator(): # not payable
  return creatorAddress

def ethWallet(): # not payable
  return ethWalletAddress

def exchangeRate(): # not payable
  return exchangeRate

def tokenReward(): # not payable
  return tokenRewardAddress

def startTime(): # not payable
  return startTime

def currentBalance(): # not payable
  return currentBalance

def totalDistributed(): # not payable
  return totalDistributed

def admin(): # not payable
  return adminAddress

def campaignUrl(): # not payable
  return campaignUrl[0 len campaignUrl.length]

#
#  Regular functions
#

def transferAdminship(address _newAdmin): # not payable
  require caller == adminAddress
  require _newAdmin
  adminAddress = _newAdmin
  log TransferAdminship(address newAdminister=adminAddress)

def ethWithdraw(): # not payable
  require caller == adminAddress
  require eth.balance(this.address) > 0
  currentBalance = 0
  call ethWalletAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  log PayOut(
        address _to=ethWalletAddress,
        uint256 _withdraw=eth.balance(this.address))

def tokenWithdraw(address token): # not payable
  require caller == adminAddress
  require token
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] > 0
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args address(token), ext_call.return_data[0]
  require ext_call.success
  log TokenWithdrawal(
        address _to=address(token),
        uint256 _withdraw=ext_call.return_data[0])

def exchange() payable: 
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] > 0
  require call.value > 10^15
  require exchangeRate
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] >= call.value / exchangeRate
  require currentBalance + call.value >= currentBalance
  currentBalance += call.value
  require totalDistributed + (call.value / exchangeRate) >= totalDistributed
  totalDistributed += call.value / exchangeRate
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, call.value / exchangeRate
  require ext_call.success
  log TokenBought(
        address _buyer=caller,
        uint256 _amount=call.value / exchangeRate)

def _fallback(?) payable: # default function
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] > 0
  require call.value > 10^15
  require exchangeRate
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_call.return_data[0] >= call.value / exchangeRate
  require currentBalance + call.value >= currentBalance
  currentBalance += call.value
  require totalDistributed + (call.value / exchangeRate) >= totalDistributed
  totalDistributed += call.value / exchangeRate
  require ext_code.size(tokenRewardAddress)
  call tokenRewardAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args caller, call.value / exchangeRate
  require ext_call.success
  log TokenBought(
        address _buyer=caller,
        uint256 _amount=call.value / exchangeRate)


