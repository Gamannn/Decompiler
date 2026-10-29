pragma solidity ^0.4.11;

contract BaseToken {

    uint256 public totalSupply;

    function totalSupply() constant returns (uint256 supply) {}

    function balanceOf(address _owner) constant returns (uint256 balance) {}

    function transfer(address _to, uint256 _value) returns (bool success) {}

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {}

    function approve(address _spender, uint256 _value) returns (bool success) {}

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {}
}

contract BonusManager {
    mapping (address => uint) public ownedBonus;
    mapping (address => int) public investorsAccounts;
    uint public finalTimestampOfBonusPeriod;
    address private registeringContractAddress;
    address public fundariaTokenBuyAddress;
    address private bonusPoolAddress;
    modifier onlyRegisteringContract {
        if (msg.sender != registeringContractAddress) throw;
        _;
    }
}

contract StandardToken is BaseToken, BonusManager {
    event Withdrawal(address, address);
    address private registeringContractAddress;
    address private bonusPoolAddress;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    mapping(address => uint) balances;
    mapping (address => mapping (address => uint)) allowed;

    function transfer(address _to, uint _value) returns (bool success) {
        if (balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function transferFrom(address _from, address _to, uint _value) returns (bool success) {
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }
    function balanceOf(address _owner) constant returns (uint balance) {
        return balances[_owner];
    }
    function approve(address _spender, uint _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
      return allowed[_owner][_spender];
    }
    function setFinalTimestampOfBonusPeriod(uint newFinalTimestampOfBonusPeriod) external {
        if (msg.sender == bonusPoolAddress) {
            if (finalTimestampOfBonusPeriod == 0 || newFinalTimestampOfBonusPeriod < finalTimestampOfBonusPeriod) {
                finalTimestampOfBonusPeriod = newFinalTimestampOfBonusPeriod;
            }
        }
    }
    function fillInvestorAccountWithBonus(address investorAccountAddress) external {
        if (ownedBonus[msg.sender] > 0) {
            if ((investorsAccounts[investorAccountAddress] != -1) &&
                (investorsAccounts[investorAccountAddress] > 0)) {

                uint bonusToSend = ownedBonus[msg.sender];

                ownedBonus[msg.sender] = 0;

                if (investorsAccounts[investorAccountAddress] == -1) {
                    investorsAccounts[investorAccountAddress] = 0;
                }

                investorsAccounts[investorAccountAddress] += bonusToSend;

                Transfer(msg.sender, investorAccountAddress, bonusToSend);
                investorAccountAddress.transfer(bonusToSend);
            }
        }
    }
    function withdrawBonus() {
        if (ownedBonus[msg.sender] > 0) {
            if (now > finalTimestampOfBonusPeriod) {
                uint amountToWithdraw = ownedBonus[msg.sender];
                ownedBonus[msg.sender] = 0;
                Withdrawal(msg.sender, amountToWithdraw);
                msg.sender.transfer(amountToWithdraw);
            }
        }
    }
    function setRegisteringContractAddress(address newRegisteringContractAddress) external {
        if (registeringContractAddress == msg.sender) {
            registeringContractAddress = newRegisteringContractAddress;
        }
    }
    function setOwnedBonus() payable {
        if (fundariaTokenBuyAddress == msg.sender) {
            ownedBonus[tx.origin] += msg.value;
        }
    }
    function registerInvestorAccount(address investorAccountAddress) {
        if (bonusPoolAddress == msg.sender || registeringContractAddress == msg.sender) {
            investorsAccounts[investorAccountAddress] = -1;
        }
    }
    function setFundariaTokenBuyAddress(address newFundariaTokenBuyAddress) {
        if (msg.sender == bonusPoolAddress) {
            fundariaTokenBuyAddress = newFundariaTokenBuyAddress;
        }
    }
}

contract FundariaToken is StandardToken {

    string public constant name = "Fundaria";
    string public constant symbol = "FDR";
    uint8 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 10000000 * (10 ** uint256(decimals));

    address public minter;

    modifier onlyMinter {
        if (msg.sender != minter) throw;
        _;
    }

    function FundariaToken() {
        totalSupply = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
    }

    function mintTokens(address receiver, uint amount) onlyMinter returns (bool success) {
        require(receiver != 0x0);
        require(amount > 0);

        balances[receiver] += amount;
        totalSupply += amount;

        return true;
    }
}

