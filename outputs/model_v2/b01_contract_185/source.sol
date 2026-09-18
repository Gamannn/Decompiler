pragma solidity ^0.4.18;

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

contract ShpToken is StandardToken, Ownable {
    using SafeMath for uint256;
    string public constant name = "ShapeShift";
    string public constant symbol = "SHP";
    uint8 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));
    function ShpToken() public {
        totalSupply_ = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        Transfer(0x0, msg.sender, INITIAL_SUPPLY);
    }
}

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;
    event Closed();

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function setAllowTransfer(bool _allowTransfer) external onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint256 tokenAmount, address beneficiary) external onlyOwner {
        shp.mint(beneficiary, tokenAmount);
        Mint(beneficiary, tokenAmount);
    }
    function totalContributions() public view returns (uint256) {
        return totalContributions;
    }
    function etherEscrowAddress() public view returns (address) {
        return etherEscrowAddress;
    }
    function trusteeAddress() public view returns (address) {
        return trustee;
    }
    function pauseContribution() external onlyOwner {
        paused = true;
    }
    function firstTierDiscountUpperLimitEther() public view returns (uint256) {
        return firstTierDiscountUpperLimitEther;
    }
    function closed() public view returns (bool) {
        return closed;
    }
    function FOURTH_TIER_DISCOUNT() public view returns (uint256) {
        return FOURTH_TIER_DISCOUNT;
    }
    function paused() public view returns (bool) {
        return paused;
    }
    function onTransfer(address _from, address _to, uint256 _amount) external view returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint256 _shpExchangeRate) external onlyOwner {
        shpExchangeRate = _shpExchangeRate;
    }
    function THIRD_TIER_DISCOUNT() public view returns (uint256) {
        return 16;
    }
    function shpExchangeRate() public view returns (uint256) {
        return shpExchangeRate;
    }
    function shp() public view returns (ShpToken) {
        return shp;
    }
    function RESERVE_EXCHANGE_SHARE() public view returns (uint256) {
        return RESERVE_EXCHANGE_SHARE;
    }
    function CALLER_EXCHANGE_SHARE() public view returns (uint256) {
        return CALLER_EXCHANGE_SHARE;
    }
    function pegEtherValues(
        uint256 _minPresaleContributionEther,
        uint256 _maxPresaleContributionEther,
        uint256 _minDiscountEther,
        uint256 _firstTierDiscountUpperLimitEther,
        uint256 _secondTierDiscountUpperLimitEther,
        uint256 _thirdTierDiscountUpperLimitEther
    ) external onlyOwner {
        minPresaleContributionEther = _minPresaleContributionEther;
        maxPresaleContributionEther = _maxPresaleContributionEther;
        minDiscountEther = _minDiscountEther;
        firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimitEther;
        secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimitEther;
        thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimitEther;
    }
    function FOUNDER_EXCHANGE_SHARE() public pure returns (uint256) {
        return FOUNDER_EXCHANGE_SHARE;
    }
    function minDiscountEther() public view returns (uint256) {
        return minDiscountEther;
    }
    function owner() public view returns (address) {
        return owner;
    }
    function BOUNTY_EXCHANGE_SHARE() public view returns (uint256) {
        return BOUNTY_EXCHANGE_SHARE;
    }
    function thirdTierDiscountUpperLimitEther() public view returns (uint256) {
        return thirdTierDiscountUpperLimitEther;
    }
    function allowTransfer() public view returns (bool) {
        return allowTransfer;
    }
    function reserveTokenCount() public view returns (uint256) {
        return reserveTokenCount;
    }
    function onApprove(address _spender, uint256 _value, uint256 _fee) external onlyApproved returns (bool success) {
        return super.approve(_spender, _value);
    }
    function changeOwner(address _newOwner) external onlyOwner {
        if (_newOwner != owner) {
            owner = _newOwner;
        }
    }
    function secondTierDiscountUpperLimitEther() public view returns (uint256) {
        return secondTierDiscountUpperLimitEther;
    }
    function maxPresaleContributionEther() public view returns (uint256) {
        return maxPresaleContributionEther;
    }
    function SECOND_TIER_DISCOUNT() public view returns (uint256) {
        return SECOND_TIER_DISCOUNT;
    }
    function resumeContribution() external onlyOwner {
        paused = false;
    }
    function minPresaleContributionEther() public view returns (uint256) {
        return minPresaleContributionEther;
    }
    function etherPaid() public view returns (uint256) {
        return etherPaid;
    }
    function bountyAddress() public view returns (address) {
        return bountyAddress;
    }
    function newOwner() public view returns (address) {
        return newOwner;
    }
    function destroyTokens(uint256 _amount, address _recipient) external onlyOwner {
        super.destroyTokens(_amount, _recipient);
    }
    function MAX_GAS_PRICE() public pure returns (uint256) {
        return 200 finney;
    }
    function FIRST_TIER_DISCOUNT() public view returns (uint256) {
        return 5;
    }
    function closeSale() external onlyOwner {
        closed = true;
        Closed();
    }
    function approvedAddresses(address _addr) public view returns (bool) {
        return approvedAddresses[_addr];
    }
    function proxyPayment(address) payable public returns (bool) {
        return true;
    }
    function setShp(address _shp) external onlyOwner {
        shp = ShpToken(_shp);
    }
    function trustee() public view returns (address) {
        return trustee;
    }
}

// dropped 1 malformed fragment(s) from the model output
