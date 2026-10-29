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

contract DiamondStake {
    event OnInvest(address, uint256);
    mapping(address => uint256) public lastInvestmentTime;
    uint256 public startBlock;
    function interestPaid(uint256 a0) internal { }
    event OnWithdrawal(address, uint256);
    event OwnershipTransferred(address, address);
    event Withdrawal(address, uint256);
    mapping(address => uint256) public investments;
    mapping(address => uint256) public balances;
    using SafeMath for uint256;
    address public owner;
    uint256 constant private dividendPercent = 10;
    uint256 constant private referralPercent = 10;
    uint256 constant private bountyPercent = 10;
    uint256 constant private maxPercent = 100;
    uint256 constant private minEth = 0.001 ether;
    uint256 constant private maxEth = 100 ether;
    uint256 constant private maxDays = 30;
    uint256 constant private maxReferrals = 10;
    uint256 constant private maxBounty = 100 ether;
    uint256 constant private maxDiamondDividend = 100 ether;
    uint256 constant private maxStake = 10000 ether;
    uint256 constant private minStake = 0.001 ether;
    uint256 constant private minStep = 0.001 ether;
    uint256 constant private maxStep = 100 ether;
    uint256 constant private maxWithdrawal = 10000 ether;
    uint256 constant private minWithdrawal = 0.001 ether;
    uint256 constant private maxFee = 100;
    uint256 constant private feePercent = 10;
    uint256 constant private maxFeePercent = 100;
    uint256 constant private minFeePercent = 1;
    uint256 constant private maxFeeAmount = 100 ether;
    uint256 constant private minFeeAmount = 0.001 ether;
    uint256 constant private maxFeeDays = 30;
    uint256 constant private minFeeDays = 1;
    uint256 constant private maxFeeRate = 100;
    uint256 constant private minFeeRate = 1;
    uint256 constant private maxFeeInterval = 30;
    uint256 constant private minFeeInterval = 1;
    uint256 constant private maxFeeCap = 100 ether;
    uint256 constant private minFeeCap = 0.001 ether;
    uint256 constant private maxFeeLimit = 10000 ether;
    uint256 constant private minFeeLimit = 0.001 ether;
    uint256 constant private maxFeeThreshold = 10000 ether;
    uint256 constant private minFeeThreshold = 0.001 ether;
    uint256 constant private maxFeeDiscount = 100;
    uint256 constant private minFeeDiscount = 1;
    uint256 constant private maxFeeBonus = 100;
    uint256 constant private minFeeBonus = 1;
    uint256 constant private maxFeePenalty = 100;
    uint256 constant private minFeePenalty = 1;
    uint256 constant private maxFeeInterest = 100;
    uint256 constant private minFeeInterest = 1;
    uint256 constant private maxFeeRebate = 100;
    uint256 constant private minFeeRebate = 1;
    uint256 constant private maxFeeCommission = 100;
    uint256 constant private minFeeCommission = 1;
    uint256 constant private maxFeeShare = 100;
    uint256 constant private minFeeShare = 1;
    uint256 constant private maxFeeSplit = 100;
    uint256 constant private minFeeSplit = 1;
    uint256 constant private maxFeeTransfer = 100;
    uint256 constant private minFeeTransfer = 1;
    uint256 constant private maxFeeWithdrawal = 100;
    uint256 constant private minFeeWithdrawal = 1;
    uint256 constant private maxFeeDeposit = 100;
    uint256 constant private minFeeDeposit = 1;
    uint256 constant private maxFeePurchase = 100;
    uint256 constant private minFeePurchase = 1;
    uint256 constant private maxFeeSale = 100;
    uint256 constant private minFeeSale = 1;
    uint256 constant private maxFeeListing = 100;
    uint256 constant private minFeeListing = 1;
    uint256 constant private maxFeeUnlisting = 100;
    uint256 constant private minFeeUnlisting = 1;
    uint256 constant private maxFeeCancel = 100;
    uint256 constant private minFeeCancel = 1;
    uint256 constant private maxFeeSettle = 100;
    uint256 constant private minFeeSettle = 1;
    uint256 constant private maxFeeResolve = 100;
    uint256 constant private minFeeResolve = 1;
    uint256 constant private maxFeeDispute = 100;
    uint256 constant private minFeeDispute = 1;
    uint256 constant private maxFeeArbitration = 100;
    uint256 constant private minFeeArbitration = 1;
    uint256 constant private maxFeeMediation = 100;
    uint256 constant private minFeeMediation = 1;
    uint256 constant private maxFeeNegotiation = 100;
    uint256 constant private minFeeNegotiation = 1;
    uint256 constant private maxFeeResolution = 100;
    uint256 constant private minFeeResolution = 1;

    function withdraw() public returns(bool){
        require(balances() > 0);

        uint256 amount = getBalance(msg.sender);

        if(amount < address(this).balance){

            if(amount > 0){
                balances[msg.sender] = balances[msg.sender].add(amount);
                msg.sender.transfer(amount);
                emit Withdrawal(msg.sender, amount);
            }
            return true;
        }else{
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
    function bounty() public {
        uint256 amount = getBalance(msg.sender);

        if(amount < maxBounty && address(this).balance > amount){
            msg.sender.transfer(amount);
            emit OnWithdrawal(msg.sender, amount);
        }
    }
    function checkWithdrawals(address _investor) view public returns (uint256) {
        return Withdrawal[_investor];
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
    function invest(address _referral) payable public {

        require(msg.value >= minEth);

        address _referredBy = _referral;

        bool _isDirectReferral = false;

        if (_referredBy != address(0) && _referredBy != msg.sender && balances[_referredBy] >= stakingRequirement()) {
            uint256 _dividend = msg.value.mul(dividendPercent).div(maxPercent);

            balances[_referral] = balances[_referral].add(_dividend);
        } else {
            _isDirectReferral = true;
        }

        if (balances[msg.sender] > 0) {
            if (!withdraw()) revert();
        }

        balances[msg.sender] = balances[msg.sender].add(msg.value);
        lastInvestmentTime[msg.sender] = now;

        address _diamondDividendAddr = diamondDividendAddr();

        if (_diamondDividendAddr != address(0)) {
            uint256 _diamondDividend = msg.value.mul(dividendPercent).div(maxPercent);

            _diamondDividendAddr.transfer(_diamondDividend);
        }

        emit OnInvest(msg.sender, msg.value);
    }
    function checkReferral(address _addr) view public returns (uint256) {
        return referrals[_addr];
    }
}

