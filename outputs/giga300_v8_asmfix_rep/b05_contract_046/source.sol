pragma solidity ^0.4.18;

contract ERC20Basic {
  uint256 public totalSupply;
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract TokenSale {
    address public creator;
    ERC20 public tokenContract;
    uint256 public tokenPrice;
    uint256 public deadline;
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Payout is TokenSale {
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAfterDeadline() {
        require(now > deadline);
        _;
    }
    modifier onlyBeforeDeadline() {
        require(now <= deadline);
        _;
    }
    modifier onlyPayoutEnabled() {
        require(payoutEnabled);
        _;
    }
    modifier onlyTokenPurchaseEnabled() {
        require(tokenPurchaseEnabled);
        _;
    }
    modifier onlyCreator() {
        require(msg.sender == creator);
        _;
    }
    address public owner;
    uint256 private constant MIN_TOKEN_PRICE = 0.001 ether;
    uint256 private constant MAX_TOKEN_PRICE = 0.01 ether;
    uint256 private constant TOKENS_PER_ETH = 10000;
    uint256 private constant MIN_PAYOUT_AMOUNT = 0.001 ether;
    uint256 private constant MIN_PAYOUT_INTERVAL = 1 days;
    bool public payoutEnabled = false;
    bool public tokenPurchaseEnabled = true;
    mapping(address => uint256) payouts;
    mapping(address => uint256) lastPayoutTime;

    function Payout(address _creator, address _tokenContract, uint256 _deadline) public payable {
        require(_creator != address(0));
        require(_tokenContract != address(0));

        require(_deadline > now);

        require(this.balance >= MIN_PAYOUT_AMOUNT);

        creator = _creator;
        tokenContract = ERC20(_tokenContract);
        deadline = _deadline;
    }
    function () external payable {
        buyTokens(msg.sender);
    }
    function buyTokens(address beneficiary) public onlyTokenPurchaseEnabled payable returns (bool success) {
        require(beneficiary != address(0));

        require(msg.value >= MIN_PAYOUT_AMOUNT);

        uint256 tokensToBuy = msg.value * TOKENS_PER_ETH / tokenPrice;

        if (!tokenContract.transferFrom(creator, this, tokensToBuy)) {
            revert();
        }

        payouts[beneficiary] += msg.value;

        return true;
    }
    function payout() public onlyPayoutEnabled onlyAfterDeadline returns (bool success) {
        require(payouts[msg.sender] > 0);

        require(lastPayoutTime[msg.sender] + MIN_PAYOUT_INTERVAL < now);

        uint256 amountToPay = payouts[msg.sender];

        payouts[msg.sender] = 0;

        lastPayoutTime[msg.sender] = now;

        if (!msg.sender.send(amountToPay)) {
            payouts[msg.sender] = amountToPay;
            return false;
        }

        return true;
    }
    function setPrice(uint256 newTokenPrice) public onlyCreator onlyTokenPurchaseEnabled {
        require(newTokenPrice >= MIN_TOKEN_PRICE && newTokenPrice <= MAX_TOKEN_PRICE);

        tokenPrice = newTokenPrice;
    }
    function setDeadline(uint256 newDeadline) public onlyCreator onlyTokenPurchaseEnabled {
        require(newDeadline > now);

        deadline = newDeadline;
    }
}

