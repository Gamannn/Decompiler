# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  stor1 is address at storage 1
  stor2 is address at storage 2
  stor3 is uint256 at storage 3
  stor5 is address at storage 5

def owner(): # not payable
  return owner

#
#  Regular functions
#

def renounceOwnership(): # not payable
  require caller == owner
  owner = 0

def getInfo(address _manager): # not payable
  require ext_code.size(stor5)
  call stor5.unknownd573a003(address _param1) with:
       gas gas_remaining wei
      args _manager
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(stor5)
  call stor5.getInterest(address addr) with:
       gas gas_remaining wei
      args _manager
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(stor5)
  call stor5.unknownd573a003(address _param1) with:
       gas gas_remaining wei
      args _manager
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[0]:
      require ext_code.size(stor5)
      call stor5.unknown04ee65c0(address _param1) with:
           gas gas_remaining wei
          args _manager
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0] <= block.timestamp
      if block.timestamp - ext_call.return_data[0] / 24 * 3600:
          require block.timestamp - ext_call.return_data[0] / 24 * 3600
          require not 0 / block.timestamp - ext_call.return_data[0] / 24 * 3600
      return ext_call.return_data[0], 0
  require ext_call.return_data[0]
  require ext_call.return_data[0] * ext_call.return_data[0] / ext_call.return_data[0] == ext_call.return_data[0]
  require ext_code.size(stor5)
  call stor5.unknown04ee65c0(address _param1) with:
       gas gas_remaining wei
      args _manager
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0] <= block.timestamp
  if not block.timestamp - ext_call.return_data[0] / 24 * 3600:
      return ext_call.return_data[0], 0
  require block.timestamp - ext_call.return_data[0] / 24 * 3600
  require block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 / block.timestamp - ext_call.return_data[0] / 24 * 3600 == ext_call.return_data[0] * ext_call.return_data[0] / 10000
  return ext_call.return_data[0], 
         block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000

def withdraw(): # not payable
  require stor3 <= block.timestamp
  if eth.balance(this.address) < 10^17:
      create contract with 0 wei
                      code: 0x608060405234801561001057600080fd5b50336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff16021790555061063e806100606000396000f30060806040526004361061006d576000357c0100000000000000000000000000000000000000000000000000000000900463ffffffff16806304ee65c014610072578063702f5e19146100c95780637aaa34701461010c578063ace9792214610163578063d573a003146101b0575b600080fd5b34801561007e57600080fd5b506100b3600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610207565b6040518082815260200191505060405180910390f35b3480156100d557600080fd5b5061010a600480360381019080803573ffffffffffffffffffffffffffffffffffffffff1690602001909291905050506102ae565b005b34801561011857600080fd5b5061014d600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610353565b6040518082815260200191505060405180910390f35b34801561016f57600080fd5b506101ae600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919080359060200190929190505050610475565b005b3480156101bc57600080fd5b506101f1600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919050505061056b565b6040518082815260200191505060405180910390f35b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561026457600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101549050919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561030957600080fd5b42600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206001018190555050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156103b057600080fd5b6729a2241af62c0000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561040d576101f49050610470565b6753444835ec580000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561046a576102589050610470565b6102bc90505b919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156104d057600080fd5b80600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000016000828254019250508190555042600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101819055505050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156105c857600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015490509190505600a165627a7a723058205603f2fbff872d0885a7e229b6c57ae3fed128b5375bea1bd219cd0e5b2e1b7300
      if not create.new_address:
          revert with ext_call.return_data[0 len return_data.size]
      stor5 = address(create.new_address)
      stor3 = block.timestamp + (168 * 24 * 3600)
      log LogNewWave(uint256 _waveStartUp=stor3)
  else:
      require ext_code.size(stor5)
      call stor5.getInterest(address addr) with:
           gas gas_remaining wei
          args caller
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_code.size(stor5)
      call stor5.unknownd573a003(address _param1) with:
           gas gas_remaining wei
          args caller
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if not ext_call.return_data[0]:
          require ext_code.size(stor5)
          call stor5.unknown04ee65c0(address _param1) with:
               gas gas_remaining wei
              args caller
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] <= block.timestamp
          if block.timestamp - ext_call.return_data[0] / 24 * 3600:
              require block.timestamp - ext_call.return_data[0] / 24 * 3600
              require not 0 / block.timestamp - ext_call.return_data[0] / 24 * 3600
          require ext_code.size(stor5)
          call stor5.unknown702f5e19(address _param1) with:
               gas gas_remaining wei
              args caller
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
      else:
          require ext_call.return_data[0]
          require ext_call.return_data[0] * ext_call.return_data[0] / ext_call.return_data[0] == ext_call.return_data[0]
          require ext_code.size(stor5)
          call stor5.unknown04ee65c0(address _param1) with:
               gas gas_remaining wei
              args caller
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_call.return_data[0] <= block.timestamp
          if not block.timestamp - ext_call.return_data[0] / 24 * 3600:
              require ext_code.size(stor5)
              call stor5.unknown702f5e19(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require block.timestamp - ext_call.return_data[0] / 24 * 3600
              require block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 / block.timestamp - ext_call.return_data[0] / 24 * 3600 == ext_call.return_data[0] * ext_call.return_data[0] / 10000
              require ext_code.size(stor5)
              call stor5.unknown702f5e19(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 > 0:
                  call caller with:
                     value block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log LogPayment(
                        address _addr=(block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000),
                        uint256 _value=caller)

def invest() payable: 
  require stor3 <= block.timestamp
  call stor1 with:
     value 5 * call.value / 100 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  call stor2 with:
     value call.value / 10 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require ext_code.size(stor5)
  call stor5.unknownd573a003(address _param1) with:
       gas gas_remaining wei
      args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[0] > 0:
      require stor3 <= block.timestamp
      if eth.balance(this.address) < 10^17:
          create contract with 0 wei
                          code: 0x608060405234801561001057600080fd5b50336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff16021790555061063e806100606000396000f30060806040526004361061006d576000357c0100000000000000000000000000000000000000000000000000000000900463ffffffff16806304ee65c014610072578063702f5e19146100c95780637aaa34701461010c578063ace9792214610163578063d573a003146101b0575b600080fd5b34801561007e57600080fd5b506100b3600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610207565b6040518082815260200191505060405180910390f35b3480156100d557600080fd5b5061010a600480360381019080803573ffffffffffffffffffffffffffffffffffffffff1690602001909291905050506102ae565b005b34801561011857600080fd5b5061014d600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610353565b6040518082815260200191505060405180910390f35b34801561016f57600080fd5b506101ae600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919080359060200190929190505050610475565b005b3480156101bc57600080fd5b506101f1600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919050505061056b565b6040518082815260200191505060405180910390f35b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561026457600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101549050919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561030957600080fd5b42600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206001018190555050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156103b057600080fd5b6729a2241af62c0000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561040d576101f49050610470565b6753444835ec580000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561046a576102589050610470565b6102bc90505b919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156104d057600080fd5b80600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000016000828254019250508190555042600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101819055505050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156105c857600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015490509190505600a165627a7a723058205603f2fbff872d0885a7e229b6c57ae3fed128b5375bea1bd219cd0e5b2e1b7300
          if not create.new_address:
              revert with ext_call.return_data[0 len return_data.size]
          stor5 = address(create.new_address)
          stor3 = block.timestamp + (168 * 24 * 3600)
          log LogNewWave(uint256 _waveStartUp=stor3)
      else:
          require ext_code.size(stor5)
          call stor5.getInterest(address addr) with:
               gas gas_remaining wei
              args caller
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(stor5)
          call stor5.unknownd573a003(address _param1) with:
               gas gas_remaining wei
              args caller
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if not ext_call.return_data[0]:
              require ext_code.size(stor5)
              call stor5.unknown04ee65c0(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0] <= block.timestamp
              if block.timestamp - ext_call.return_data[0] / 24 * 3600:
                  require block.timestamp - ext_call.return_data[0] / 24 * 3600
                  require not 0 / block.timestamp - ext_call.return_data[0] / 24 * 3600
              require ext_code.size(stor5)
              call stor5.unknown702f5e19(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require ext_call.return_data[0]
              require ext_call.return_data[0] * ext_call.return_data[0] / ext_call.return_data[0] == ext_call.return_data[0]
              require ext_code.size(stor5)
              call stor5.unknown04ee65c0(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0] <= block.timestamp
              if not block.timestamp - ext_call.return_data[0] / 24 * 3600:
                  require ext_code.size(stor5)
                  call stor5.unknown702f5e19(address _param1) with:
                       gas gas_remaining wei
                      args caller
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
              else:
                  require block.timestamp - ext_call.return_data[0] / 24 * 3600
                  require block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 / block.timestamp - ext_call.return_data[0] / 24 * 3600 == ext_call.return_data[0] * ext_call.return_data[0] / 10000
                  require ext_code.size(stor5)
                  call stor5.unknown702f5e19(address _param1) with:
                       gas gas_remaining wei
                      args caller
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 > 0:
                      call caller with:
                         value block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log LogPayment(
                            address _addr=(block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000),
                            uint256 _value=caller)
  mem[132] = call.value
  require ext_code.size(stor5)
  call stor5.unknownace97922(address _param1, uint256 _param2) with:
       gas gas_remaining wei
      args caller, call.value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if calldata.size == 20:
      mem[128 len calldata.size] = call.data[0 len calldata.size]
      if mem[128 len 20] != caller:
          call mem[128 len 20] with:
             value call.value / 20 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log LogReferralInvestment(
                address _referrer=call.value,
                address _referral=caller,
                uint256 _value=mem[128 len 20])
  log LogInvestment(
        address _addr=call.value,
        uint256 _value=caller)

def _fallback(?) payable: # default function
  require stor3 <= block.timestamp
  if not call.value:
      if eth.balance(this.address) < 10^17:
          create contract with 0 wei
                          code: 0x608060405234801561001057600080fd5b50336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff16021790555061063e806100606000396000f30060806040526004361061006d576000357c0100000000000000000000000000000000000000000000000000000000900463ffffffff16806304ee65c014610072578063702f5e19146100c95780637aaa34701461010c578063ace9792214610163578063d573a003146101b0575b600080fd5b34801561007e57600080fd5b506100b3600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610207565b6040518082815260200191505060405180910390f35b3480156100d557600080fd5b5061010a600480360381019080803573ffffffffffffffffffffffffffffffffffffffff1690602001909291905050506102ae565b005b34801561011857600080fd5b5061014d600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610353565b6040518082815260200191505060405180910390f35b34801561016f57600080fd5b506101ae600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919080359060200190929190505050610475565b005b3480156101bc57600080fd5b506101f1600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919050505061056b565b6040518082815260200191505060405180910390f35b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561026457600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101549050919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561030957600080fd5b42600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206001018190555050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156103b057600080fd5b6729a2241af62c0000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561040d576101f49050610470565b6753444835ec580000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561046a576102589050610470565b6102bc90505b919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156104d057600080fd5b80600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000016000828254019250508190555042600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101819055505050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156105c857600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015490509190505600a165627a7a723058205603f2fbff872d0885a7e229b6c57ae3fed128b5375bea1bd219cd0e5b2e1b7300
          if not create.new_address:
              revert with ext_call.return_data[0 len return_data.size]
          stor5 = address(create.new_address)
          stor3 = block.timestamp + (168 * 24 * 3600)
          log LogNewWave(uint256 _waveStartUp=stor3)
      else:
          require ext_code.size(stor5)
          call stor5.getInterest(address addr) with:
               gas gas_remaining wei
              args caller
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          require ext_code.size(stor5)
          call stor5.unknownd573a003(address _param1) with:
               gas gas_remaining wei
              args caller
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          if not ext_call.return_data[0]:
              require ext_code.size(stor5)
              call stor5.unknown04ee65c0(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0] <= block.timestamp
              if block.timestamp - ext_call.return_data[0] / 24 * 3600:
                  require block.timestamp - ext_call.return_data[0] / 24 * 3600
                  require not 0 / block.timestamp - ext_call.return_data[0] / 24 * 3600
              require ext_code.size(stor5)
              call stor5.unknown702f5e19(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
          else:
              require ext_call.return_data[0]
              require ext_call.return_data[0] * ext_call.return_data[0] / ext_call.return_data[0] == ext_call.return_data[0]
              require ext_code.size(stor5)
              call stor5.unknown04ee65c0(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_call.return_data[0] <= block.timestamp
              if not block.timestamp - ext_call.return_data[0] / 24 * 3600:
                  require ext_code.size(stor5)
                  call stor5.unknown702f5e19(address _param1) with:
                       gas gas_remaining wei
                      args caller
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
              else:
                  require block.timestamp - ext_call.return_data[0] / 24 * 3600
                  require block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 / block.timestamp - ext_call.return_data[0] / 24 * 3600 == ext_call.return_data[0] * ext_call.return_data[0] / 10000
                  require ext_code.size(stor5)
                  call stor5.unknown702f5e19(address _param1) with:
                       gas gas_remaining wei
                      args caller
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 > 0:
                      call caller with:
                         value block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log LogPayment(
                            address _addr=(block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000),
                            uint256 _value=caller)
  else:
      call stor1 with:
         value 5 * call.value / 100 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call stor2 with:
         value call.value / 10 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require ext_code.size(stor5)
      call stor5.unknownd573a003(address _param1) with:
           gas gas_remaining wei
          args caller
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if ext_call.return_data[0] > 0:
          require stor3 <= block.timestamp
          if eth.balance(this.address) < 10^17:
              create contract with 0 wei
                              code: 0x608060405234801561001057600080fd5b50336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff16021790555061063e806100606000396000f30060806040526004361061006d576000357c0100000000000000000000000000000000000000000000000000000000900463ffffffff16806304ee65c014610072578063702f5e19146100c95780637aaa34701461010c578063ace9792214610163578063d573a003146101b0575b600080fd5b34801561007e57600080fd5b506100b3600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610207565b6040518082815260200191505060405180910390f35b3480156100d557600080fd5b5061010a600480360381019080803573ffffffffffffffffffffffffffffffffffffffff1690602001909291905050506102ae565b005b34801561011857600080fd5b5061014d600480360381019080803573ffffffffffffffffffffffffffffffffffffffff169060200190929190505050610353565b6040518082815260200191505060405180910390f35b34801561016f57600080fd5b506101ae600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919080359060200190929190505050610475565b005b3480156101bc57600080fd5b506101f1600480360381019080803573ffffffffffffffffffffffffffffffffffffffff16906020019092919050505061056b565b6040518082815260200191505060405180910390f35b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561026457600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101549050919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff1614151561030957600080fd5b42600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206001018190555050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156103b057600080fd5b6729a2241af62c0000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561040d576101f49050610470565b6753444835ec580000600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015411151561046a576102589050610470565b6102bc90505b919050565b6000809054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156104d057600080fd5b80600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000016000828254019250508190555042600160008473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff168152602001908152602001600020600101819055505050565b60008060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161415156105c857600080fd5b600160008373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020016000206000015490509190505600a165627a7a723058205603f2fbff872d0885a7e229b6c57ae3fed128b5375bea1bd219cd0e5b2e1b7300
              if not create.new_address:
                  revert with ext_call.return_data[0 len return_data.size]
              stor5 = address(create.new_address)
              stor3 = block.timestamp + (168 * 24 * 3600)
              log LogNewWave(uint256 _waveStartUp=stor3)
          else:
              require ext_code.size(stor5)
              call stor5.getInterest(address addr) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              require ext_code.size(stor5)
              call stor5.unknownd573a003(address _param1) with:
                   gas gas_remaining wei
                  args caller
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              if not ext_call.return_data[0]:
                  require ext_code.size(stor5)
                  call stor5.unknown04ee65c0(address _param1) with:
                       gas gas_remaining wei
                      args caller
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require return_data.size >= 32
                  require ext_call.return_data[0] <= block.timestamp
                  if block.timestamp - ext_call.return_data[0] / 24 * 3600:
                      require block.timestamp - ext_call.return_data[0] / 24 * 3600
                      require not 0 / block.timestamp - ext_call.return_data[0] / 24 * 3600
                  require ext_code.size(stor5)
                  call stor5.unknown702f5e19(address _param1) with:
                       gas gas_remaining wei
                      args caller
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
              else:
                  require ext_call.return_data[0]
                  require ext_call.return_data[0] * ext_call.return_data[0] / ext_call.return_data[0] == ext_call.return_data[0]
                  require ext_code.size(stor5)
                  call stor5.unknown04ee65c0(address _param1) with:
                       gas gas_remaining wei
                      args caller
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  require return_data.size >= 32
                  require ext_call.return_data[0] <= block.timestamp
                  if not block.timestamp - ext_call.return_data[0] / 24 * 3600:
                      require ext_code.size(stor5)
                      call stor5.unknown702f5e19(address _param1) with:
                           gas gas_remaining wei
                          args caller
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  else:
                      require block.timestamp - ext_call.return_data[0] / 24 * 3600
                      require block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 / block.timestamp - ext_call.return_data[0] / 24 * 3600 == ext_call.return_data[0] * ext_call.return_data[0] / 10000
                      require ext_code.size(stor5)
                      call stor5.unknown702f5e19(address _param1) with:
                           gas gas_remaining wei
                          args caller
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 > 0:
                          call caller with:
                             value block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log LogPayment(
                                address _addr=(block.timestamp - ext_call.return_data[0] / 24 * 3600 * ext_call.return_data[0] * ext_call.return_data[0] / 10000),
                                uint256 _value=caller)
      mem[132] = call.value
      require ext_code.size(stor5)
      call stor5.unknownace97922(address _param1, uint256 _param2) with:
           gas gas_remaining wei
          args caller, call.value
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if calldata.size == 20:
          mem[128 len calldata.size] = call.data[0 len calldata.size]
          if mem[128 len 20] != caller:
              call mem[128 len 20] with:
                 value call.value / 20 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log LogReferralInvestment(
                    address _referrer=call.value,
                    address _referral=caller,
                    uint256 _value=mem[128 len 20])
      log LogInvestment(
            address _addr=call.value,
            uint256 _value=caller)


