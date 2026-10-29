pragma solidity ^0.4.24;

contract BonusManager {
    mapping (address => uint256) public investorsAccounts;
    mapping (address => int256) public ownedBonus;
    uint256 public finalTimestampOfBonusPeriod;
    address public fundariaTokenBuyAddress;
    address public setRegisteringContractAddress;
    address public bonusTokenBuyAddress;
    event SetFinalTimestampOfBonusPeriodEvent(uint256 timestamp);
    event RegisterInvestorAccountEvent(address investorAccount);
    event WithdrawBonusEvent(address investorAccount, uint256 amount);
    modifier onlyOwnerOrSetRegisteringContractAddress {
        require(msg.sender == owner || msg.sender == setRegisteringContractAddress);
        _;
    }
}

contract FundariaToken {
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_value > 0 );
        require(balances[msg.sender] >= _value);
        require(balances[_to] + _value > balances[_to]);

        balances[msg.sender] -= _value;
        balances[_to] += _value;
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value > 0 );
        require(balances[_from] >= _value);
        require(balances[_to] + _value > balances[_to]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] -= _value;
        balances[_to] += _value;
        allowed[_from][msg.sender] -= _value;
        emit Transfer(_from, _to, _value);
        return true;
    }
    function setFinalTimestampOfBonusPeriod(uint256 _finalTimestampOfBonusPeriod) public {
        if (msg.sender == bonusTokenBuyAddress) {
            if(finalTimestampOfBonusPeriod == 0 || _finalTimestampOfBonusPeriod < finalTimestampOfBonusPeriod) {
                finalTimestampOfBonusPeriod = _finalTimestampOfBonusPeriod;
            }
        }
    }
    function fillInvestorAccountWithBonus(address investorAccount) external payable {
        if(investorsAccounts[msg.sender] > 0 && (ownedBonus[investorAccount] != -1 && ownedBonus[investorAccount] > 0)){
            uint256 bonusAmount = investorsAccounts[msg.sender];
            investorsAccounts[msg.sender] = 0;
            ownedBonus[investorAccount] += bonusAmount;
            emit WithdrawBonusEvent(investorAccount, bonusAmount);
            investorAccount.transfer(bonusAmount);
        }
    }
    function withdrawBonus() public {
        if(ownedBonus[msg.sender] > 0){
            if(now > finalTimestampOfBonusPeriod){
                uint256 amount = ownedBonus[msg.sender];
                ownedBonus[msg.sender] = 0;
                emit WithdrawBonusEvent(msg.sender, amount);
                msg.sender.transfer(amount);
            }
        }
    }
    function setOwnedBonus() public payable {
        if (msg.sender == setRegisteringContractAddress) {
            ownedBonus[tx.origin] += msg.value;
        }
    }
    function registerInvestorAccount(address investorAccount) external {
        if (msg.sender == setRegisteringContractAddress || msg.sender == owner) {
            investorsAccounts[investorAccount] = 1;
        }
    }
    function setFundariaTokenBuyAddress(address _fundariaTokenBuyAddress) public onlyOwnerOrSetRegisteringContractAddress {
        if (bonusTokenBuyAddress != address(0)) {
            fundariaTokenBuyAddress = _fundariaTokenBuyAddress;
        }
    }
}

