pragma solidity ^0.4.18;

contract FundariaTokenBuy is Ownable {
    modifier onlyOwner() { _; }
    modifier Ownable() { _; }

    address public tokenSaleContractAddress;
    address public tokenContractAddress;

    event TokenBought(
        address indexed buyer,
        uint256 amountOfTokens,
        uint256 amountOfEther
    );

    modifier onlyTokenSaleContract() {
        require(msg.sender == tokenSaleContractAddress);
        _;
    }

    function setTokenSaleContractAddress(address _tokenSaleContractAddress) external onlyOwner {
        tokenSaleContractAddress = _tokenSaleContractAddress;
    }

    function setTokenContractAddress(address _tokenContractAddress) external onlyOwner {
        tokenContractAddress = _tokenContractAddress;
    }

    function buyTokens(address _investorAddress, uint256 _amountOfTokens) external payable onlyTokenSaleContract returns(bool success) {
        require(_amountOfTokens > 0);

        TokenERC20 tokenContract = TokenERC20(tokenContractAddress);
        require(tokenContract.transferFrom(this, _investorAddress, _amountOfTokens));

        emit TokenBought(_investorAddress, _amountOfTokens, msg.value);

        return true;
    }
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract BonusManager {
    mapping(address => uint256) public ownedBonus;
    mapping(address => int256) public investorsAccounts;
    uint256 public finalTimestampOfBonusPeriod;
    address public fundariaTokenBuyAddress;
    address public registeringContractAddress;
    address public bonusHolderAddress;
    event InvestorAccountRegistered(address investorAddress);
    event InvestorAccountFilledWithBonus(address investorAddress, uint256 bonusAmount);
    event WithdrawalCompleted(address investorAddress, uint256 withdrawalAmount);
    modifier onlyRegisteringContract() {
        require(msg.sender == registeringContractAddress);
        _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract TokenERC20 is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setFinalTimestampOfBonusPeriod(uint256 _finalTimestampOfBonusPeriod) external {
        if (msg.sender == bonusHolderAddress) {
            if (finalTimestampOfBonusPeriod == 0 || finalTimestampOfBonusPeriod < _finalTimestampOfBonusPeriod) {
                finalTimestampOfBonusPeriod = _finalTimestampOfBonusPeriod;
            }
        }
    }
    function fillInvestorAccountWithBonus(address _investorAddress) external {
        require(ownedBonus[msg.sender] > 0 && (investorsAccounts[_investorAddress] == -1 || investorsAccounts[_investorAddress] > 0));

        uint256 bonusAmount = ownedBonus[msg.sender];

        ownedBonus[msg.sender] = 0;

        if(investorsAccounts[_investorAddress] == -1) {
            investorsAccounts[_investorAddress] = 0;
        }

        investorsAccounts[_investorAddress] += bonusAmount;

        emit InvestorAccountFilledWithBonus(_investorAddress, bonusAmount);

        _investorAddress.transfer(bonusAmount);
    }
    function withdrawBonus() external {
        if (ownedBonus[msg.sender] > 0 && now > finalTimestampOfBonusPeriod) {
            uint256 withdrawalAmount = ownedBonus[msg.sender];
            ownedBonus[msg.sender] = 0;

            emit WithdrawalCompleted(msg.sender, withdrawalAmount);

            msg.sender.transfer(withdrawalAmount);
        }
    }
    function setRegisteringContractAddress(address _registeringContractAddress) external {
        if (msg.sender == bonusHolderAddress) {
            fundariaTokenBuyAddress = _registeringContractAddress;
        }
    }
    function setOwnedBonus() external payable onlyRegisteringContract {
        ownedBonus[msg.origin] += msg.value;
    }
    function registerInvestorAccount(address _investorAddress) external {
        if (msg.sender == bonusHolderAddress || msg.sender == fundariaTokenBuyAddress) {
            investorsAccounts[_investorAddress] = 0;
            emit InvestorAccountRegistered(_investorAddress);
        }
    }
    function setFundariaTokenBuyAddress(address _fundariaTokenBuyAddress) external {
        if (msg.sender == bonusHolderAddress) {
            fundariaTokenBuyAddress = _fundariaTokenBuyAddress;
        }
    }
}

