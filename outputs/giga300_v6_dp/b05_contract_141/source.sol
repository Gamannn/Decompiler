pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Decompiled {
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    uint256;
    address;
    mapping(address => uint256);
    event OnWithdrawal(address indexed sender, uint256 amount);
    uint256;
    mapping(address => uint256);
    uint256;
    uint256;
    event Withdrawal(address indexed sender, uint256 amount);
    mapping(address => uint256);
    uint256;


    function withdraw()
    public
    returns(bool)
    {
        require(balance() > 0);

        uint256 amount = getBalance(msg.sender);

        if(amount < address(this).balance) {

            amount = amount.add(0.001 ether);

            balances[msg.sender] = balances[msg.sender].sub(amount);

            msg.sender.transfer(amount);

            emit Withdrawal(msg.sender, amount);
        } else {

            return false;
        }
    }
    function minimum()
    public
    view
    returns (uint256)
    {
        return minEth;
    }
    function stakingRequirement()
        public
        view
        returns(uint256)
    {
        return minStake;
    }
    function checkInvestments(address _investor) view public returns (uint256) {
        return investments[_investor];
    }
    function owner() public view returns (address) {
        return owner;
    }
    function bounty() public {
        uint256 amount = getBalance(msg.sender);

        if(amount < maxBounty && address(this).balance > amount){
            msg.sender.transfer(amount);
            emit OnWithdrawal(msg.sender, amount);
        }
    }
    function checkWithdrawals(address _investor) view public returns (uint256) {
        return withdrawals[_investor];
    }
    function checkBalance()
        public
        view
        returns(uint256)
    {
        return getBalance(msg.sender);
    }
    function diamondDividendAddr() public view returns (address) {
        return diamondDividendAddress;
    }
    function step()
    public
    view
    returns(uint256)
    {
    	return _step;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function getBalance(address _addr) view public returns (uint256) {
        uint256 _interest = investments[_addr].sub(principal(_addr));
        uint256 _balance = principal(_addr).mul(balancePercent()).div(maxPercent).add(_interest);

        return _balance;
    }
    function principal(address _addr) view private returns (uint256) {
        return investments[_addr].sub(interestPaid(_addr));
    }
    function balancePercent() view private returns (uint256) {
        return now.sub(startBlock).div(1 days);
    }
    function () external payable {
        invest(0x0);
    }
    function invest(address _referral) payable external {

        require(msg.value >= minEth);

        address _referredBy = _referral;

        if (_referredBy != msg.sender && balances[_referredBy] >= stakingRequirement()) {
            balances[_referredBy] = balances[_referredBy].add(msg.value.mul(referralPercent).div(maxPercent));
        }

        if (balances[msg.sender] > 0 && !checkBalance()) {
            withdrawals[msg.sender] = 0;
        }

        balances[msg.sender] = balances[msg.sender].add(msg.value);
        investments[msg.sender] = now;

        address _diamondDividendAddr = diamondDividendAddr();
        if (_diamondDividendAddr.send(msg.value.mul(dividendPercent).div(maxPercent))) {
            emit Invest(msg.sender, msg.value);
        }
    }
    function checkReferral(address _addr) view public returns (uint256) {
        return referrals[_addr];
    }
}


// dropped 1 malformed fragment(s) from the model output
