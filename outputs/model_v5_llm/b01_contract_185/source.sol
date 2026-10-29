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

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ShpToken is StandardToken, Ownable {

    string public constant name = "ShapeShift Token";
    string public constant symbol = "SHP";
    uint8 public constant decimals = 18;

    uint256 public constant INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));

    function ShpToken() public {
        totalSupply = INITIAL_SUPPLY;
        balances[owner] = INITIAL_SUPPLY;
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

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;
    event Closed(uint256 timeClosed);

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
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
    function setAllowTransfer(bool _allowTransfer) public onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint256 _tokensToMint, address _contributor) external onlyOwner {
        shp.mint(_contributor, _tokensToMint);

        Mint(_contributor, msg.value, _tokensToMint);
    }
    function totalContributions() external view returns (uint256) {
        return totalContributions;
    }
    function etherEscrowAddress() public view returns (address out) {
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
    function paused() public view returns (bool currentlyPaused) {
        return paused;
    }
    function onTransfer(address _from, address _to, uint256 _amount) external returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint256 rate) external onlyOwner {
        shpExchangeRate = rate;
    }
    function transferOwnership(address newOwner_, address trustee_) public onlyOwner {
        require(!closed);
        require(newOwner_ != address(0));
        require(trustee_ != address(0));
        super.transferOwnership(newOwner_);
        Ownable(trustee_).transferOwnership(owner);
    }
    function founderTokenCount() external view returns (uint256) {
        return totalFounder;
    }
    function THIRD_TIER_DISCOUNT() public view returns (uint256) {
        return THIRD_TIER_DISCOUNT;
    }
    function shpExchangeRate() public view returns (uint256 rate) {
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
        uint256 _etherPaid,
        uint256 _totalContributions,
        uint256 _minPresaleContributionEther,
        uint256 _maxPresaleContributionEther,
        uint256 _minDiscountEther,
        uint256 _shpExchangeRate

    ) external onlyOwner {
        etherPaid = _etherPaid;
        totalContributions = _totalContributions;
        minPresaleContributionEther = _minPresaleContributionEther;
        maxPresaleContributionEther = _maxPresaleContributionEther;
        minDiscountEther = _minDiscountEther;
        shpExchangeRate = _shpExchangeRate;
    }
    function FOUNDER_EXCHANGE_SHARE() public view returns (uint256) {
        return FOUNDER_EXCHANGE_SHARE;
    }
    function minDiscountEther() public view returns (uint256) {
        return minDiscountEther;
    }
    function owner() public view returns (address) {
        return owner;
    }
    function BOUNTY_EXCHANGE_SHARE() public pure returns (uint256) {
        return BOUNTY_EXCHANGE_SHARE;
    }
    function thirdTierDiscountUpperLimitEther() public view returns (uint256) {
        return thirdTierDiscountUpperLimitEther;
    }
    function allowTransfer() public view returns (bool) {
        return allowTransfer;
    }
    function reserveTokenCount() external view returns (uint256) {
        return totalReserved;
    }
    function onApprove(address , address , uint256 ) public constant returns (bool) {
        return allowTransfer;
    }
    function changeOwner(address _newOwner) public onlyOwner {
        if (_newOwner != address(0)) {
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
    function destroyTokens(uint256 _amount, address _burner) external onlyOwner {
        shp.destroy(_amount, _burner);
    }
    function MAX_GAS_PRICE() public pure returns (uint256) {
        return MAX_GAS_PRICE;
    }
    function FIRST_TIER_DISCOUNT() public view returns (uint256) {
        return FIRST_TIER_DISCOUNT;
    }
    function closeSale() external onlyOwner {
        closed = true;
        Closed(now);
    }
    function approvedAddresses(address addr) public view returns (bool) {
        return approvedAddresses[addr];
    }
    function proxyPayment(address ) public payable returns (bool) {
        return !paused;
    }
    function setShp(address _shp) public onlyOwner {
        shp = ShpToken(_shp);
    }
    function trustee() public view returns (address) {
        return trustee;
    }
}
