# Palkeoramix decompiler. 

const decimals = 18
const totalEthereumBalance = eth.balance(this.address)

def storage:
  stor0 is uint8 at storage 0
  stor0 is address at storage 0
  owner is address at storage 0 offset 8
  name is array of uint256 at storage 1
  symbol is array of uint256 at storage 2
  stor3 is uint8 at storage 3
  stor3 is uint8 at storage 3 offset 8
  stor3 is uint8 at storage 3 offset 16
  invested is mapping of uint256 at storage 4
  balanceOf is mapping of uint256 at storage 5
  totalInvestor is uint256 at storage 6
  totalDonation is uint256 at storage 7
  totalSupply is uint256 at storage 8
  totalContractBalance is uint256 at storage 9
  stor10 is uint256 at storage 10
  stor11 is mapping of uint8 at storage 11

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def totalInvestor(): # not payable
  return totalInvestor

def owner(): # not payable
  return owner

def myTokens(): # not payable
  return balanceOf[caller]

def symbol(): # not payable
  return symbol[0 len symbol.length]

def totalContractBalance(): # not payable
  return totalContractBalance

def getInvested(): # not payable
  return invested[caller]

def investedETH(address _param1): # not payable
  return invested[_param1]

def checkGameListed(address _contract): # not payable
  return bool(stor11[address(_contract)])

def totalDonation(): # not payable
  return totalDonation

#
#  Regular functions
#

def addGame(address _gameAddress): # not payable
  require caller == owner
  stor11[address(_gameAddress)] = 1

def removeGame(address _contractAddress): # not payable
  require caller == owner
  stor11[address(_contractAddress)] = 0

def myEthBalanceOfNoFee(): # not payable
  if not balanceOf[caller]:
      return 0
  require stor10 * balanceOf[caller] / balanceOf[caller] == stor10
  return (stor10 * balanceOf[caller] / 10^18)

def ethBalanceOfNoFee(address _customerAddress): # not payable
  if not balanceOf[address(_customerAddress)]:
      return 0
  require stor10 * balanceOf[address(_customerAddress)] / balanceOf[address(_customerAddress)] == stor10
  return (stor10 * balanceOf[address(_customerAddress)] / 10^18)

def appreciateTokenPrice() payable: 
  require 1 == bool(stor11[caller])
  require call.value + totalContractBalance >= totalContractBalance
  totalContractBalance += call.value
  require call.value + totalDonation >= totalDonation
  totalDonation += call.value
  if 10^18 < totalSupply:
      if not totalContractBalance:
          require totalSupply
          stor10 = 0 / totalSupply
      else:
          require 10^18 * totalContractBalance / totalContractBalance == 10^18
          require totalSupply
          stor10 = 10^18 * totalContractBalance / totalSupply

def _fallback(?) payable: # default function
  require 1 == bool(stor11[caller])
  require call.value + totalContractBalance >= totalContractBalance
  totalContractBalance += call.value
  require call.value + totalDonation >= totalDonation
  totalDonation += call.value
  if 10^18 < totalSupply:
      if not totalContractBalance:
          require totalSupply
          stor10 = 0 / totalSupply
      else:
          require 10^18 * totalContractBalance / totalContractBalance == 10^18
          require totalSupply
          stor10 = 10^18 * totalContractBalance / totalSupply

def buyingPrice(bool includeFees): # not payable
  if not includeFees:
      return stor10
  if not stor10:
      if not stor10:
          return stor10
      require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
      return (stor10 + (uint8(stor3.field_16) * stor10 / 100))
  require uint8(stor3.field_0) * stor10 / stor10 == uint8(stor3.field_0)
  if not stor10:
      return ((uint8(stor3.field_0) * stor10 / 100) + stor10)
  require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
  return ((uint8(stor3.field_0) * stor10 / 100) + stor10 + (uint8(stor3.field_16) * stor10 / 100))

def sellingPrice(bool includeFees): # not payable
  if not includeFees:
      return stor10
  if not stor10:
      if not stor10:
          return stor10
      require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
      return (stor10 - (uint8(stor3.field_16) * stor10 / 100))
  require uint8(stor3.field_8) * stor10 / stor10 == uint8(stor3.field_8)
  if not stor10:
      return (stor10 - (uint8(stor3.field_8) * stor10 / 100))
  require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
  return (stor10 - (uint8(stor3.field_8) * stor10 / 100) - (uint8(stor3.field_16) * stor10 / 100))

def transfer(address recipient, uint256 amount): # not payable
  if bool(uint8(stor0.field_0)) != 1:
      require caller == owner
  require amount <= balanceOf[caller]
  if amount > 0:
      if not amount:
          require amount <= balanceOf[caller]
          balanceOf[caller] -= amount
          require amount + balanceOf[recipient] >= balanceOf[recipient]
          balanceOf[address(recipient)] = amount + balanceOf[recipient]
          require 0 <= totalSupply
          if 10^18 < totalSupply:
              if not totalContractBalance:
                  require totalSupply
                  stor10 = 0 / totalSupply
              else:
                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                  require totalSupply
                  stor10 = 10^18 * totalContractBalance / totalSupply
      else:
          require amount / amount == 1
          require amount <= balanceOf[caller]
          balanceOf[caller] -= amount
          require amount - (amount / 100) + balanceOf[recipient] >= balanceOf[recipient]
          balanceOf[address(recipient)] = amount - (amount / 100) + balanceOf[recipient]
          require amount / 100 <= totalSupply
          totalSupply -= amount / 100
          if 10^18 < totalSupply - (amount / 100):
              if not totalContractBalance:
                  require totalSupply
                  stor10 = 0 / totalSupply
              else:
                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                  require totalSupply
                  stor10 = 10^18 * totalContractBalance / totalSupply
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def myEthBalanceOf(): # not payable
  if not stor10:
      if not stor10:
          if not balanceOf[caller]:
              return 0
          require stor10 * balanceOf[caller] / balanceOf[caller] == stor10
          return (stor10 * balanceOf[caller] / 10^18)
      require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
      if not balanceOf[caller]:
          return 0
      require (stor10 * balanceOf[caller]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[caller]) / balanceOf[caller] == stor10 - (uint8(stor3.field_16) * stor10 / 100)
      return ((stor10 * balanceOf[caller]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[caller]) / 10^18)
  require uint8(stor3.field_8) * stor10 / stor10 == uint8(stor3.field_8)
  if not stor10:
      if not balanceOf[caller]:
          return 0
      require (stor10 * balanceOf[caller]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[caller]) / balanceOf[caller] == stor10 - (uint8(stor3.field_8) * stor10 / 100)
      return ((stor10 * balanceOf[caller]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[caller]) / 10^18)
  require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
  if not balanceOf[caller]:
      return 0
  require (stor10 * balanceOf[caller]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[caller]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[caller]) / balanceOf[caller] == stor10 - (uint8(stor3.field_8) * stor10 / 100) - (uint8(stor3.field_16) * stor10 / 100)
  return ((stor10 * balanceOf[caller]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[caller]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[caller]) / 10^18)

def calculateTokensReceived(uint256 _ethereumToSpend): # not payable
  if not _ethereumToSpend:
      if not _ethereumToSpend:
          if not _ethereumToSpend:
              if stor10:
                  return (0 / stor10)
          else:
              require 10^18 * _ethereumToSpend / _ethereumToSpend == 10^18
              if stor10:
                  return (10^18 * _ethereumToSpend / stor10)
      else:
          require uint8(stor3.field_0) * _ethereumToSpend / _ethereumToSpend == uint8(stor3.field_0)
          if not _ethereumToSpend - (uint8(stor3.field_0) * _ethereumToSpend / 100):
              if stor10:
                  return (0 / stor10)
          else:
              require (10^18 * _ethereumToSpend) - (10^18 * uint8(stor3.field_0) * _ethereumToSpend / 100) / _ethereumToSpend - (uint8(stor3.field_0) * _ethereumToSpend / 100) == 10^18
              if stor10:
                  return ((10^18 * _ethereumToSpend) - (10^18 * uint8(stor3.field_0) * _ethereumToSpend / 100) / stor10)
  else:
      require uint8(stor3.field_16) * _ethereumToSpend / _ethereumToSpend == uint8(stor3.field_16)
      if not _ethereumToSpend:
          if not _ethereumToSpend - (uint8(stor3.field_16) * _ethereumToSpend / 100):
              if stor10:
                  return (0 / stor10)
          else:
              require (10^18 * _ethereumToSpend) - (10^18 * uint8(stor3.field_16) * _ethereumToSpend / 100) / _ethereumToSpend - (uint8(stor3.field_16) * _ethereumToSpend / 100) == 10^18
              if stor10:
                  return ((10^18 * _ethereumToSpend) - (10^18 * uint8(stor3.field_16) * _ethereumToSpend / 100) / stor10)
      else:
          require uint8(stor3.field_0) * _ethereumToSpend / _ethereumToSpend == uint8(stor3.field_0)
          if not _ethereumToSpend - (uint8(stor3.field_0) * _ethereumToSpend / 100) - (uint8(stor3.field_16) * _ethereumToSpend / 100):
              if stor10:
                  return (0 / stor10)
          else:
              require (10^18 * _ethereumToSpend) - (10^18 * uint8(stor3.field_0) * _ethereumToSpend / 100) - (10^18 * uint8(stor3.field_16) * _ethereumToSpend / 100) / _ethereumToSpend - (uint8(stor3.field_0) * _ethereumToSpend / 100) - (uint8(stor3.field_16) * _ethereumToSpend / 100) == 10^18
              if stor10:
                  return ((10^18 * _ethereumToSpend) - (10^18 * uint8(stor3.field_0) * _ethereumToSpend / 100) - (10^18 * uint8(stor3.field_16) * _ethereumToSpend / 100) / stor10)
  ('iszero', ('stor', ('name', 'stor10', 10)))
  revert

def ethBalanceOf(address _param1): # not payable
  if not stor10:
      if not stor10:
          if not balanceOf[address(_param1)]:
              return 0
          require stor10 * balanceOf[address(_param1)] / balanceOf[address(_param1)] == stor10
          return (stor10 * balanceOf[address(_param1)] / 10^18)
      require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
      if not balanceOf[address(_param1)]:
          return 0
      require (stor10 * balanceOf[address(_param1)]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[address(_param1)]) / balanceOf[address(_param1)] == stor10 - (uint8(stor3.field_16) * stor10 / 100)
      return ((stor10 * balanceOf[address(_param1)]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[address(_param1)]) / 10^18)
  require uint8(stor3.field_8) * stor10 / stor10 == uint8(stor3.field_8)
  if not stor10:
      if not balanceOf[address(_param1)]:
          return 0
      require (stor10 * balanceOf[address(_param1)]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[address(_param1)]) / balanceOf[address(_param1)] == stor10 - (uint8(stor3.field_8) * stor10 / 100)
      return ((stor10 * balanceOf[address(_param1)]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[address(_param1)]) / 10^18)
  require uint8(stor3.field_16) * stor10 / stor10 == uint8(stor3.field_16)
  if not balanceOf[address(_param1)]:
      return 0
  require (stor10 * balanceOf[address(_param1)]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[address(_param1)]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[address(_param1)]) / balanceOf[address(_param1)] == stor10 - (uint8(stor3.field_8) * stor10 / 100) - (uint8(stor3.field_16) * stor10 / 100)
  return ((stor10 * balanceOf[address(_param1)]) - (uint8(stor3.field_8) * stor10 / 100 * balanceOf[address(_param1)]) - (uint8(stor3.field_16) * stor10 / 100 * balanceOf[address(_param1)]) / 10^18)

def payWithToken(uint256 _eth, address _player_address): # not payable
  require 1 == bool(stor11[caller])
  require _eth > 0
  if not balanceOf[address(_player_address)]:
      require _eth <= 0
  else:
      require stor10 * balanceOf[address(_player_address)] / balanceOf[address(_player_address)] == stor10
      require _eth <= stor10 * balanceOf[address(_player_address)] / 10^18
  if not _eth:
      require stor10
      require 0 / stor10 <= balanceOf[address(_player_address)]
      if not 0 / stor10:
          require 0 / stor10 <= balanceOf[address(_player_address)]
          require 0 / stor10 <= totalSupply
          totalSupply -= 0 / stor10
          balanceOf[address(_player_address)] -= 0 / stor10
          require 0 <= totalContractBalance
          if 10^18 < totalSupply:
              if not totalContractBalance:
                  require totalSupply
                  stor10 = 0 / totalSupply
              else:
                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                  require totalSupply
                  stor10 = 10^18 * totalContractBalance / totalSupply
          call caller with:
               gas 2300 wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          else:
              return 0
      require stor10 * 0 / stor10 / 0 / stor10 == stor10
      require 0 / stor10 <= balanceOf[address(_player_address)]
      require 0 / stor10 <= totalSupply
      totalSupply -= 0 / stor10
      balanceOf[address(_player_address)] -= 0 / stor10
      require stor10 * 0 / stor10 / 10^18 <= totalContractBalance
      totalContractBalance -= stor10 * 0 / stor10 / 10^18
      if 10^18 < totalSupply:
          if not totalContractBalance:
              require totalSupply
              stor10 = 0 / totalSupply
          else:
              require 10^18 * totalContractBalance / totalContractBalance == 10^18
              require totalSupply
              stor10 = 10^18 * totalContractBalance / totalSupply
      call caller with:
         value stor10 * 0 / stor10 / 10^18 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      return (stor10 * 0 / stor10 / 10^18)
  require 10^18 * _eth / _eth == 10^18
  require stor10
  require 10^18 * _eth / stor10 <= balanceOf[address(_player_address)]
  if not 10^18 * _eth / stor10:
      require 10^18 * _eth / stor10 <= balanceOf[address(_player_address)]
      require 10^18 * _eth / stor10 <= totalSupply
      totalSupply -= 10^18 * _eth / stor10
      balanceOf[address(_player_address)] -= 10^18 * _eth / stor10
      require 0 <= totalContractBalance
      if 10^18 < totalSupply:
          if not totalContractBalance:
              require totalSupply
              stor10 = 0 / totalSupply
          else:
              require 10^18 * totalContractBalance / totalContractBalance == 10^18
              require totalSupply
              stor10 = 10^18 * totalContractBalance / totalSupply
      call caller with:
           gas 2300 wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      else:
          return 0
  require stor10 * 10^18 * _eth / stor10 / 10^18 * _eth / stor10 == stor10
  require 10^18 * _eth / stor10 <= balanceOf[address(_player_address)]
  require 10^18 * _eth / stor10 <= totalSupply
  totalSupply -= 10^18 * _eth / stor10
  balanceOf[address(_player_address)] -= 10^18 * _eth / stor10
  require stor10 * 10^18 * _eth / stor10 / 10^18 <= totalContractBalance
  totalContractBalance -= stor10 * 10^18 * _eth / stor10 / 10^18
  if 10^18 < totalSupply:
      if not totalContractBalance:
          require totalSupply
          stor10 = 0 / totalSupply
      else:
          require 10^18 * totalContractBalance / totalContractBalance == 10^18
          require totalSupply
          stor10 = 10^18 * totalContractBalance / totalSupply
  call caller with:
     value stor10 * 10^18 * _eth / stor10 / 10^18 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return (stor10 * 10^18 * _eth / stor10 / 10^18)

def sellToken(uint256 amountToken): # not payable
  if bool(uint8(stor0.field_0)) != 1:
      require caller == owner
  require balanceOf[caller] > 0
  require amountToken <= balanceOf[caller]
  if not amountToken:
      require amountToken <= totalSupply
      totalSupply -= amountToken
      require amountToken <= balanceOf[caller]
      balanceOf[caller] = balanceOf[caller] - amountToken
      require stor10
      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
      balanceOf[address(stor0.field_0)] += 0 / stor10
      require (0 / stor10) + totalSupply >= totalSupply
      totalSupply += 0 / stor10
      log onBuyEvent(
            address from=address(stor0.field_0),
            uint256 tokens=0 / stor10)
      require 0 <= totalContractBalance
      if 10^18 < totalSupply:
          if not totalContractBalance:
              require totalSupply
              stor10 = 0 / totalSupply
          else:
              require 10^18 * totalContractBalance / totalContractBalance == 10^18
              require totalSupply
              stor10 = 10^18 * totalContractBalance / totalSupply
      log onSellEvent(
            address from=caller,
            uint256 tokens=amountToken)
      call caller with:
           gas 2300 wei
  else:
      require stor10 * amountToken / amountToken == stor10
      if not stor10 * amountToken / 10^18:
          if not stor10 * amountToken / 10^18:
              require amountToken <= totalSupply
              totalSupply -= amountToken
              require amountToken <= balanceOf[caller]
              balanceOf[caller] = balanceOf[caller] - amountToken
              require stor10
              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
              balanceOf[address(stor0.field_0)] += 0 / stor10
              require (0 / stor10) + totalSupply >= totalSupply
              totalSupply += 0 / stor10
              log onBuyEvent(
                    address from=address(stor0.field_0),
                    uint256 tokens=0 / stor10)
              require stor10 * amountToken / 10^18 <= totalContractBalance
              totalContractBalance -= stor10 * amountToken / 10^18
              if 10^18 < totalSupply:
                  if not totalContractBalance:
                      require totalSupply
                      stor10 = 0 / totalSupply
                  else:
                      require 10^18 * totalContractBalance / totalContractBalance == 10^18
                      require totalSupply
                      stor10 = 10^18 * totalContractBalance / totalSupply
              log onSellEvent(
                    address from=caller,
                    uint256 tokens=amountToken)
              call caller with:
                 value stor10 * amountToken / 10^18 wei
                   gas 2300 * is_zero(value) wei
          else:
              require uint8(stor3.field_16) * stor10 * amountToken / 10^18 / stor10 * amountToken / 10^18 == uint8(stor3.field_16)
              require amountToken <= totalSupply
              totalSupply -= amountToken
              require amountToken <= balanceOf[caller]
              balanceOf[caller] = balanceOf[caller] - amountToken
              if not uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100:
                  require stor10
                  require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                  balanceOf[address(stor0.field_0)] += 0 / stor10
                  require (0 / stor10) + totalSupply >= totalSupply
                  totalSupply += 0 / stor10
                  log onBuyEvent(
                        address from=address(stor0.field_0),
                        uint256 tokens=0 / stor10)
              else:
                  require uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 == uint8(-uint8(stor3.field_8) + 100)
                  if not uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                  else:
                      require 10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 == 10^18
                      require stor10
                      require (10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10
                      require (10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10) + totalSupply >= totalSupply
                      totalSupply += 10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10)
              require (stor10 * amountToken / 10^18) - (uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100) <= totalContractBalance
              totalContractBalance = totalContractBalance - (stor10 * amountToken / 10^18) + (uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100)
              if 10^18 < totalSupply:
                  if not totalContractBalance:
                      require totalSupply
                      stor10 = 0 / totalSupply
                  else:
                      require 10^18 * totalContractBalance / totalContractBalance == 10^18
                      require totalSupply
                      stor10 = 10^18 * totalContractBalance / totalSupply
              log onSellEvent(
                    address from=caller,
                    uint256 tokens=amountToken)
              call caller with:
                 value (stor10 * amountToken / 10^18) - (uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100) wei
                   gas 2300 * is_zero(value) wei
      else:
          require uint8(stor3.field_8) * stor10 * amountToken / 10^18 / stor10 * amountToken / 10^18 == uint8(stor3.field_8)
          if not stor10 * amountToken / 10^18:
              require amountToken <= totalSupply
              totalSupply -= amountToken
              require amountToken <= balanceOf[caller]
              balanceOf[caller] = balanceOf[caller] - amountToken
              require stor10
              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
              balanceOf[address(stor0.field_0)] += 0 / stor10
              require (0 / stor10) + totalSupply >= totalSupply
              totalSupply += 0 / stor10
              log onBuyEvent(
                    address from=address(stor0.field_0),
                    uint256 tokens=0 / stor10)
              require (stor10 * amountToken / 10^18) - (uint8(stor3.field_8) * stor10 * amountToken / 10^18 / 100) <= totalContractBalance
              totalContractBalance = totalContractBalance - (stor10 * amountToken / 10^18) + (uint8(stor3.field_8) * stor10 * amountToken / 10^18 / 100)
              if 10^18 < totalSupply:
                  if not totalContractBalance:
                      require totalSupply
                      stor10 = 0 / totalSupply
                  else:
                      require 10^18 * totalContractBalance / totalContractBalance == 10^18
                      require totalSupply
                      stor10 = 10^18 * totalContractBalance / totalSupply
              log onSellEvent(
                    address from=caller,
                    uint256 tokens=amountToken)
              call caller with:
                 value (stor10 * amountToken / 10^18) - (uint8(stor3.field_8) * stor10 * amountToken / 10^18 / 100) wei
                   gas 2300 * is_zero(value) wei
          else:
              require uint8(stor3.field_16) * stor10 * amountToken / 10^18 / stor10 * amountToken / 10^18 == uint8(stor3.field_16)
              require amountToken <= totalSupply
              totalSupply -= amountToken
              require amountToken <= balanceOf[caller]
              balanceOf[caller] = balanceOf[caller] - amountToken
              if not uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100:
                  require stor10
                  require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                  balanceOf[address(stor0.field_0)] += 0 / stor10
                  require (0 / stor10) + totalSupply >= totalSupply
                  totalSupply += 0 / stor10
                  log onBuyEvent(
                        address from=address(stor0.field_0),
                        uint256 tokens=0 / stor10)
              else:
                  require uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 == uint8(-uint8(stor3.field_8) + 100)
                  if not uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                  else:
                      require 10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 == 10^18
                      require stor10
                      require (10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10
                      require (10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10) + totalSupply >= totalSupply
                      totalSupply += 10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=10^18 * uint8(-uint8(stor3.field_8) + 100) * uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100 / 100 / stor10)
              require (stor10 * amountToken / 10^18) - (uint8(stor3.field_8) * stor10 * amountToken / 10^18 / 100) - (uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100) <= totalContractBalance
              totalContractBalance = totalContractBalance - (stor10 * amountToken / 10^18) + (uint8(stor3.field_8) * stor10 * amountToken / 10^18 / 100) + (uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100)
              if 10^18 < totalSupply:
                  if not totalContractBalance:
                      require totalSupply
                      stor10 = 0 / totalSupply
                  else:
                      require 10^18 * totalContractBalance / totalContractBalance == 10^18
                      require totalSupply
                      stor10 = 10^18 * totalContractBalance / totalSupply
              log onSellEvent(
                    address from=caller,
                    uint256 tokens=amountToken)
              call caller with:
                 value (stor10 * amountToken / 10^18) - (uint8(stor3.field_8) * stor10 * amountToken / 10^18 / 100) - (uint8(stor3.field_16) * stor10 * amountToken / 10^18 / 100) wei
                   gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def buyTokenFromGame(address _customerAddress) payable: 
  require 1 == bool(stor11[caller])
  require call.value >= 10^14
  if not invested[caller]:
      require totalInvestor + 1 >= totalInvestor
      totalInvestor++
  require call.value + invested[caller] >= invested[caller]
  invested[caller] += call.value
  if not call.value:
      if not call.value:
          require stor10
          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
          balanceOf[address(stor0.field_0)] += 0 / stor10
          require (0 / stor10) + totalSupply >= totalSupply
          totalSupply += 0 / stor10
          log onBuyEvent(
                address from=address(stor0.field_0),
                uint256 tokens=0 / stor10)
          if not call.value:
              require stor10
              require (0 / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
              balanceOf[address(_customerAddress)] += 0 / stor10
              require (0 / stor10) + totalSupply >= totalSupply
              totalSupply += 0 / stor10
              log onBuyEvent(
                    address from=address(_customerAddress),
                    uint256 tokens=0 / stor10)
              require call.value + totalContractBalance >= totalContractBalance
              totalContractBalance += call.value
              if 10^18 < totalSupply:
                  if not totalContractBalance:
                      require totalSupply
                      stor10 = 0 / totalSupply
                  else:
                      require 10^18 * totalContractBalance / totalContractBalance == 10^18
                      require totalSupply
                      stor10 = 10^18 * totalContractBalance / totalSupply
              return (0 / stor10)
          require 10^18 * call.value / call.value == 10^18
          require stor10
          require (10^18 * call.value / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
          balanceOf[address(_customerAddress)] += 10^18 * call.value / stor10
          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
          totalSupply += 10^18 * call.value / stor10
          log onBuyEvent(
                address from=address(_customerAddress),
                uint256 tokens=10^18 * call.value / stor10)
          require call.value + totalContractBalance >= totalContractBalance
          totalContractBalance += call.value
          if 10^18 < totalSupply:
              if not totalContractBalance:
                  require totalSupply
                  stor10 = 0 / totalSupply
              else:
                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                  require totalSupply
                  stor10 = 10^18 * totalContractBalance / totalSupply
          return (10^18 * call.value / stor10)
      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
      require stor10
      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
      balanceOf[address(stor0.field_0)] += 0 / stor10
      require (0 / stor10) + totalSupply >= totalSupply
      totalSupply += 0 / stor10
      log onBuyEvent(
            address from=address(stor0.field_0),
            uint256 tokens=0 / stor10)
      if not call.value - (uint8(stor3.field_0) * call.value / 100):
          require stor10
          require (0 / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
          balanceOf[address(_customerAddress)] += 0 / stor10
          require (0 / stor10) + totalSupply >= totalSupply
          totalSupply += 0 / stor10
          log onBuyEvent(
                address from=address(_customerAddress),
                uint256 tokens=0 / stor10)
          require call.value + totalContractBalance >= totalContractBalance
          totalContractBalance += call.value
          if 10^18 < totalSupply:
              if not totalContractBalance:
                  require totalSupply
                  stor10 = 0 / totalSupply
              else:
                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                  require totalSupply
                  stor10 = 10^18 * totalContractBalance / totalSupply
          return (0 / stor10)
      require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
      require stor10
      require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
      balanceOf[address(_customerAddress)] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
      require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
      totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
      log onBuyEvent(
            address from=address(_customerAddress),
            uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
      require call.value + totalContractBalance >= totalContractBalance
      totalContractBalance += call.value
      if 10^18 < totalSupply:
          if not totalContractBalance:
              require totalSupply
              stor10 = 0 / totalSupply
          else:
              require 10^18 * totalContractBalance / totalContractBalance == 10^18
              require totalSupply
              stor10 = 10^18 * totalContractBalance / totalSupply
      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
  if not call.value:
      if not uint8(stor3.field_16) * call.value / 100:
          require stor10
          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
          balanceOf[address(stor0.field_0)] += 0 / stor10
          require (0 / stor10) + totalSupply >= totalSupply
          totalSupply += 0 / stor10
          log onBuyEvent(
                address from=address(stor0.field_0),
                uint256 tokens=0 / stor10)
      else:
          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
          if not uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
              require stor10
              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
              balanceOf[address(stor0.field_0)] += 0 / stor10
              require (0 / stor10) + totalSupply >= totalSupply
              totalSupply += 0 / stor10
              log onBuyEvent(
                    address from=address(stor0.field_0),
                    uint256 tokens=0 / stor10)
          else:
              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
              require stor10
              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
              log onBuyEvent(
                    address from=address(stor0.field_0),
                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
      if not call.value - (uint8(stor3.field_16) * call.value / 100):
          require stor10
          require (0 / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
          balanceOf[address(_customerAddress)] += 0 / stor10
          require (0 / stor10) + totalSupply >= totalSupply
          totalSupply += 0 / stor10
          log onBuyEvent(
                address from=address(_customerAddress),
                uint256 tokens=0 / stor10)
          require call.value + totalContractBalance >= totalContractBalance
          totalContractBalance += call.value
          if 10^18 < totalSupply:
              if not totalContractBalance:
                  require totalSupply
                  stor10 = 0 / totalSupply
              else:
                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                  require totalSupply
                  stor10 = 10^18 * totalContractBalance / totalSupply
          return (0 / stor10)
      require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
      require stor10
      require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
      balanceOf[address(_customerAddress)] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
      require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
      totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
      log onBuyEvent(
            address from=address(_customerAddress),
            uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
      require call.value + totalContractBalance >= totalContractBalance
      totalContractBalance += call.value
      if 10^18 < totalSupply:
          if not totalContractBalance:
              require totalSupply
              stor10 = 0 / totalSupply
          else:
              require 10^18 * totalContractBalance / totalContractBalance == 10^18
              require totalSupply
              stor10 = 10^18 * totalContractBalance / totalSupply
      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
  require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
  if not uint8(stor3.field_16) * call.value / 100:
      require stor10
      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
      balanceOf[address(stor0.field_0)] += 0 / stor10
      require (0 / stor10) + totalSupply >= totalSupply
      totalSupply += 0 / stor10
      log onBuyEvent(
            address from=address(stor0.field_0),
            uint256 tokens=0 / stor10)
  else:
      require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
      if not uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
          require stor10
          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
          balanceOf[address(stor0.field_0)] += 0 / stor10
          require (0 / stor10) + totalSupply >= totalSupply
          totalSupply += 0 / stor10
          log onBuyEvent(
                address from=address(stor0.field_0),
                uint256 tokens=0 / stor10)
      else:
          require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
          require stor10
          require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
          balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
          require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
          totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
          log onBuyEvent(
                address from=address(stor0.field_0),
                uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
  if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
      require stor10
      require (0 / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
      balanceOf[address(_customerAddress)] += 0 / stor10
      require (0 / stor10) + totalSupply >= totalSupply
      totalSupply += 0 / stor10
      log onBuyEvent(
            address from=address(_customerAddress),
            uint256 tokens=0 / stor10)
      require call.value + totalContractBalance >= totalContractBalance
      totalContractBalance += call.value
      if 10^18 < totalSupply:
          if not totalContractBalance:
              require totalSupply
              stor10 = 0 / totalSupply
          else:
              require 10^18 * totalContractBalance / totalContractBalance == 10^18
              require totalSupply
              stor10 = 10^18 * totalContractBalance / totalSupply
      return (0 / stor10)
  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
  require stor10
  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[address(_customerAddress)] >= balanceOf[address(_customerAddress)]
  balanceOf[address(_customerAddress)] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
  log onBuyEvent(
        address from=address(_customerAddress),
        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
  require call.value + totalContractBalance >= totalContractBalance
  totalContractBalance += call.value
  if 10^18 < totalSupply:
      if not totalContractBalance:
          require totalSupply
          stor10 = 0 / totalSupply
      else:
          require 10^18 * totalContractBalance / totalContractBalance == 10^18
          require totalSupply
          stor10 = 10^18 * totalContractBalance / totalSupply
  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)

def buyToken() payable: 
  if 1 == bool(uint8(stor0.field_0)):
      if uint8(stor0.field_0):
          require call.value >= 10^14
          if not invested[caller]:
              require totalInvestor + 1 >= totalInvestor
              totalInvestor++
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value - (uint8(stor3.field_0) * call.value / 100):
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                  else:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if not call.value:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                      else:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (10^18 * call.value / stor10)
                      ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                  else:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
          else:
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value - (uint8(stor3.field_0) * call.value / 100):
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                              require totalSupply
                              stor10 = 0 / totalSupply
                  else:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (10^18 * call.value / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                              require totalSupply
                              stor10 = 0 / totalSupply
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if not totalContractBalance:
                              require totalSupply
                              stor10 = 0 / totalSupply
                          else:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                              require totalSupply
                              stor10 = 10^18 * totalContractBalance / totalSupply
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if not call.value:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              if totalContractBalance:
                                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                              else:
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                              if totalContractBalance:
                                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                              else:
                                  require totalSupply
                                  stor10 = 0 / totalSupply
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                                  if totalContractBalance:
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                                  if totalContractBalance:
                                      require 10^18 * totalContractBalance / totalContractBalance == 10^18
                                  else:
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  if totalContractBalance:
                  else:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                              if totalContractBalance:
                                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                              else:
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              if totalContractBalance:
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if not uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                                  if totalContractBalance:
                          else:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
      else:
          uint8(stor0.field_0) = 1
          require call.value >= 10^14
          if not invested[caller]:
              require totalInvestor + 1 >= totalInvestor
              totalInvestor++
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if not call.value:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                  else:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if not call.value - (uint8(stor3.field_0) * call.value / 100):
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                      else:
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                      require call.value + totalContractBalance >= totalContractBalance
                      totalContractBalance += call.value
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                  else:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
          else:
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if not call.value:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (10^18 * call.value / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                              require totalSupply
                              stor10 = 0 / totalSupply
                  else:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if not call.value - (uint8(stor3.field_0) * call.value / 100):
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                      else:
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          if totalContractBalance:
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                              if totalContractBalance:
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
                  else:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                              if totalContractBalance:
                                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                              else:
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              if totalContractBalance:
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if not uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                                  if totalContractBalance:
                          else:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
  else:
      require caller == owner
      if uint8(stor0.field_0):
          require call.value >= 10^14
          if not invested[caller]:
              require totalInvestor + 1 >= totalInvestor
              totalInvestor++
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if not call.value:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                  else:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if not call.value - (uint8(stor3.field_0) * call.value / 100):
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                      else:
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                      require call.value + totalContractBalance >= totalContractBalance
                      totalContractBalance += call.value
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                  else:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
          else:
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if not call.value:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (10^18 * call.value / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                              require totalSupply
                              stor10 = 0 / totalSupply
                  else:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if not call.value - (uint8(stor3.field_0) * call.value / 100):
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                      else:
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          if totalContractBalance:
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                              if totalContractBalance:
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
                  else:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                              if totalContractBalance:
                                  require 10^18 * totalContractBalance / totalContractBalance == 10^18
                              else:
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              if totalContractBalance:
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if not uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                                  if totalContractBalance:
                          else:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
      else:
          uint8(stor0.field_0) = 1
          require call.value >= 10^14
          if not invested[caller]:
              require totalInvestor + 1 >= totalInvestor
              totalInvestor++
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value - (uint8(stor3.field_0) * call.value / 100):
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                  else:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if not call.value:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                      else:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                      require call.value + totalContractBalance >= totalContractBalance
                      totalContractBalance += call.value
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if not call.value:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                  else:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if not uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                          else:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
          else:
              require call.value + invested[caller] >= invested[caller]
              invested[caller] += call.value
              if not call.value:
                  if call.value:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if call.value - (uint8(stor3.field_0) * call.value / 100):
                          require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) == 10^18
                          require stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10) + totalSupply >= totalSupply
                          totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) / stor10)
                      else:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if totalContractBalance:
                  else:
                      require stor10
                      require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                      balanceOf[address(stor0.field_0)] += 0 / stor10
                      require (0 / stor10) + totalSupply >= totalSupply
                      totalSupply += 0 / stor10
                      log onBuyEvent(
                            address from=address(stor0.field_0),
                            uint256 tokens=0 / stor10)
                      if not call.value:
                          require stor10
                          require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=0 / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (0 / stor10)
                          if totalContractBalance:
                              require 10^18 * totalContractBalance / totalContractBalance == 10^18
                          else:
                      else:
                          require 10^18 * call.value / call.value == 10^18
                          require stor10
                          require (10^18 * call.value / stor10) + balanceOf[caller] >= balanceOf[caller]
                          balanceOf[caller] += 10^18 * call.value / stor10
                          require (10^18 * call.value / stor10) + totalSupply >= totalSupply
                          totalSupply += 10^18 * call.value / stor10
                          log onBuyEvent(
                                address from=caller,
                                uint256 tokens=10^18 * call.value / stor10)
                          require call.value + totalContractBalance >= totalContractBalance
                          totalContractBalance += call.value
                          if 10^18 >= totalSupply:
                              return (10^18 * call.value / stor10)
                          if totalContractBalance:
              else:
                  require uint8(stor3.field_16) * call.value / call.value == uint8(stor3.field_16)
                  if not call.value:
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if call.value - (uint8(stor3.field_16) * call.value / 100):
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                              if totalContractBalance:
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                          else:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if not call.value - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return ((10^18 * call.value) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
                  else:
                      require uint8(stor3.field_0) * call.value / call.value == uint8(stor3.field_0)
                      if not uint8(stor3.field_16) * call.value / 100:
                          require stor10
                          require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                          balanceOf[address(stor0.field_0)] += 0 / stor10
                          require (0 / stor10) + totalSupply >= totalSupply
                          totalSupply += 0 / stor10
                          log onBuyEvent(
                                address from=address(stor0.field_0),
                                uint256 tokens=0 / stor10)
                          if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                              require stor10
                              require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=0 / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return (0 / stor10)
                          else:
                              require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                              require stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                              balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                              totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                              log onBuyEvent(
                                    address from=caller,
                                    uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
                              if 10^18 >= totalSupply:
                                  return ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                          ('lt', 1000000000000000000, ('stor', ('name', 'totalSupply', 8)))
                      else:
                          require uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / uint8(stor3.field_16) * call.value / 100 == uint8(-uint8(stor3.field_0) + 100)
                          if not uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100:
                              require stor10
                              require (0 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 0 / stor10
                              require (0 / stor10) + totalSupply >= totalSupply
                              totalSupply += 0 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=0 / stor10)
                              if call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                              else:
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                                  require call.value + totalContractBalance >= totalContractBalance
                                  totalContractBalance += call.value
                                  if 10^18 >= totalSupply:
                                      return (0 / stor10)
                          else:
                              require 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 == 10^18
                              require stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + balanceOf[address(stor0.field_0)] >= balanceOf[address(stor0.field_0)]
                              balanceOf[address(stor0.field_0)] += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              require (10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10) + totalSupply >= totalSupply
                              totalSupply += 10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10
                              log onBuyEvent(
                                    address from=address(stor0.field_0),
                                    uint256 tokens=10^18 * uint8(-uint8(stor3.field_0) + 100) * uint8(stor3.field_16) * call.value / 100 / 100 / stor10)
                              if not call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100):
                                  require stor10
                                  require (0 / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += 0 / stor10
                                  require (0 / stor10) + totalSupply >= totalSupply
                                  totalSupply += 0 / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=0 / stor10)
                              else:
                                  require (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / call.value - (uint8(stor3.field_0) * call.value / 100) - (uint8(stor3.field_16) * call.value / 100) == 10^18
                                  require stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + balanceOf[caller] >= balanceOf[caller]
                                  balanceOf[caller] += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  require ((10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10) + totalSupply >= totalSupply
                                  totalSupply += (10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10
                                  log onBuyEvent(
                                        address from=caller,
                                        uint256 tokens=(10^18 * call.value) - (10^18 * uint8(stor3.field_0) * call.value / 100) - (10^18 * uint8(stor3.field_16) * call.value / 100) / stor10)
                              require call.value + totalContractBalance >= totalContractBalance
                              totalContractBalance += call.value
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


