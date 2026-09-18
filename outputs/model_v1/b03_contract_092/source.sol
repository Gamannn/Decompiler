pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract CardPayout {
    using SafeMath for uint;
    uint public cardPrice;
    uint public baseCardLimit;
    uint public maxCardLimit;
    uint public minCardLimit;
    uint public maxPayout;
    address public opAddr;
    address public owner;
    address public superOwner;
    mapping(address => uint) public cardCount;
    mapping(address => uint) public payoutAmount;
    mapping(address => bool) public superOwners;
    event Payout(address indexed _payoutAddress, uint _amount);
    event SuperOwnerAdded(address indexed _superOwner);
    event SuperOwnerRemoved(address indexed _superOwner);
    modifier onlySuperOwner {
        require(superOwners[msg.sender]);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyOp {
        require(msg.sender == opAddr);
        _;
    }

    function pf(address _payoutAddress) public view returns (uint) {
        uint payout = opAddr.balance.mul(maxPayout.sub(payoutAmount[_payoutAddress])).div(maxPayout);
        if (payout > 0) {
            return payout.mul(cardCount[_payoutAddress]).sub(payout.mul(baseCardLimit)).mul(100).div(maxCardLimit.sub(baseCardLimit));
        } else {
            return payoutAmount[_payoutAddress];
        }
    }
    function bmc(uint _cardPrice, uint _baseCardLimit, address _payoutAddress) public payable {
        require(_cardPrice >= cardPrice && _cardPrice <= maxCardLimit);
        require(_baseCardLimit >= baseCardLimit && _baseCardLimit <= maxCardLimit);
        require(payoutAmount[_payoutAddress] + msg.value <= maxPayout);

        cardPrice = _cardPrice;
        baseCardLimit = _baseCardLimit;
        payoutAmount[_payoutAddress] += msg.value;
        Payout(_payoutAddress, msg.value);
    }
    function snpb(uint _maxPayout) external onlyOwner {
        maxPayout = _maxPayout;
    }
    function bc(uint _cardPrice, address _payoutAddress) payable public {
        require(_cardPrice >= cardPrice && _cardPrice <= maxCardLimit);
        require(payoutAmount[_payoutAddress] + msg.value <= maxPayout);

        cardPrice = _cardPrice;
        payoutAmount[_payoutAddress] += msg.value;
    }
    function gcard(uint _cardPrice, address _payoutAddress) public payable {
        require(msg.value >= cardPrice.mul(_cardPrice));
        require(cardCount[_payoutAddress] < maxCardLimit);

        CardPayoutInterface cp = new CardPayoutInterface();
        cp.setOp(opAddr);
        cp.sgc(_cardPrice);
        cp.sgpc(_cardPrice);
        cp.smg(_cardPrice);
        cp.snb(_cardPrice);
        cp.srb(_cardPrice);
        cp.payout(_payoutAddress);
        cp.payoutX(_payoutAddress, msg.value.sub(cp.pf(_payoutAddress)));
        cp.cd();
        cp.cd1(_payoutAddress);
        cp.ccg(_payoutAddress);
        cp.cg();
        cp.bc(_cardPrice, _payoutAddress);
        cardCount[_payoutAddress] = cardCount[_payoutAddress].add(1);
    }
    function sgc(uint _baseCardLimit) external onlyOwner {
        baseCardLimit = _baseCardLimit;
    }
    function sdc(address _opAddr) external onlyOwner {
        if (_opAddr != address(0)) {
            opAddr = _opAddr;
        } else {
            opAddr = address(0);
        }
    }
    function payoutX(address _payoutAddress, uint _amount) external payable onlyOp {
        require(_payoutAddress != address(0));
        if (_amount > this.balance) {
            _payoutAddress.transfer(this.balance);
        } else {
            _payoutAddress.transfer(_amount);
        }
    }
    function sgpc(uint _maxPayout) external onlyOwner {
        maxPayout = _maxPayout;
    }
    function smg(uint _maxCardLimit) external onlyOwner {
        maxCardLimit = _maxCardLimit;
    }
    function setOp(address _opAddr) external onlyOwner {
        require(_opAddr != address(0));
        opAddr = _opAddr;
    }
    function cg() public payable {
        CardPayout opContract = CardPayout(opAddr);
        opContract.acceptOp.value(msg.value)(cardPrice,baseCardLimit,maxCardLimit,minCardLimit,maxPayout);
        emit Payout(msg.sender,msg.value);
    }
    function sc(uint _cardPrice, uint _baseCardLimit, uint _maxCardLimit, uint _minCardLimit, uint _maxPayout) onlyOwner public {
        cardPrice = _cardPrice;
        baseCardLimit = _baseCardLimit;
        maxCardLimit = _maxCardLimit;
        minCardLimit = _minCardLimit;
        maxPayout = _maxPayout;
        CardPayout cp = new CardPayout();
        cp.setOp(opAddr);
    }
    function acceptOp() external onlyOp {
        require(opAddr != address(0));
        owner = opAddr;
        opAddr = address(0);
    }
    function srb(uint _newCardPrice) public onlyOwner {
        cardPrice = _newCardPrice;
    }
    function payout(address _payoutAddress) external payable onlyOwner {
        _payout(_payoutAddress, this.balance);
    }
}

// dropped 2 malformed fragment(s) from the model output
