pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract CryptoToken {
    using SafeMath for uint256;
    address public owner;
    uint256 public totalSupply;
    string public name;
    string public symbol;
    uint256 public decimals;
    uint256 public buyPrice;
    uint256 public sellPrice;
    uint256 public totalEthereumBalance;
    uint256 public totalFundCollected;
    uint256 public totalLaunchFundCollected;
    uint256 public totalDonation;
    uint256 public totalPlayer;
    address public distributionAddress;
    address public approvedAddress1;
    address public approvedAddress2;
    address public atomicSwapAddress;
    uint256 public constant launchFee = 1000000000000000000;
    uint256 public constant launchFund = 1000000000000000000;
    uint256 public constant donation = 1000000000000000000;
    uint256 public constant fee = 1000000000000000000;
    uint256 public constant minimumDeposit = 100000000000000000;
    uint256 public constant maximumDeposit = 100000000000000000000;
    uint256 public constant minimumWithdrawal = 100000000000000000;
    uint256 public constant maximumWithdrawal = 100000000000000000000;
    uint256 public constant minimumSell = 100000000000000000;
    uint256 public constant maximumSell = 100000000000000000000;
    bool public postLaunch;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public deposits;
    mapping(address => uint256) public withdrawals;
    mapping(address => uint256) public dividendsOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyApprovedAddress1() {
        require(msg.sender == approvedAddress1);
        _;
    }
    modifier onlyApprovedAddress2() {
        require(msg.sender == approvedAddress2);
        _;
    }
    modifier onlyPostLaunch() {
        require(postLaunch);
        _;
    }
    modifier onlyPreLaunch() {
        require(!postLaunch);
        _;
    }
    modifier onlyMinimumDeposit(uint256 amount) {
        require(amount >= minimumDeposit);
        _;
    }
    modifier onlyMaximumDeposit(uint256 amount) {
        require(amount <= maximumDeposit);
        _;
    }
    modifier onlyMinimumWithdrawal(uint256 amount) {
        require(amount >= minimumWithdrawal);
        _;
    }
    modifier onlyMaximumWithdrawal(uint256 amount) {
        require(amount <= maximumWithdrawal);
        _;
    }
    modifier onlyMinimumSell(uint256 amount) {
        require(amount >= minimumSell);
        _;
    }
    modifier onlyMaximumSell(uint256 amount) {
        require(amount <= maximumSell);
        _;
    }
    modifier onlyAtomicSwapAddress() {
        require(msg.sender == atomicSwapAddress);
        _;
    }

    function calculateTokensReceived(uint256 eth) public view returns (uint256) {
        return calculateEthereumReceived(eth).sub(fee.div(buyPrice));
    }
    function distributeLaunchFund() public onlyPreLaunch onlyPostLaunch {
        totalLaunchFundCollected = totalLaunchFundCollected.add(totalEthereumBalance.mul(launchFee).div(totalSupply));
        postLaunch = true;
    }
    function calculateEthereumReceived(uint256 _amountOfTokens) public view returns (uint256) {
        require(_amountOfTokens <= totalLaunchFundCollected);

        return calculateEthereumReceivedFromTotalLaunchFund(_amountOfTokens).sub(fee.div(buyPrice));
    }
    function myDividends() public view returns (uint256) {
        return dividendsOf[msg.sender];
    }
    function withdraw() public {
        uint256 eth = myDividends();
        require(eth > 0);

        address investor = msg.sender;
        eth = eth.mul(10**decimals).add(deposits[investor]);
        deposits[investor] = eth;
        investor.transfer(eth);
        dividendsOf[investor] = dividendsOf[investor].add(eth);
        emit Withdrawals(investor, eth);
    }
    function setAtomicSwapAddress() external onlyApprovedAddress1 onlyAtomicSwapAddress {
        atomicSwapAddress = msg.sender;
    }
    function approveAddress1(address _approvedAddress1) public onlyOwner {
        approvedAddress1 = _approvedAddress1;
    }
    function myTokens() public view returns (uint256) {
        return balanceOf[msg.sender];
    }
    function approveAddress2(address _atomicSwapAddress) external onlyApprovedAddress2 {
        atomicSwapAddress = _atomicSwapAddress;
    }
    function setSymbol(string newSymbol) external onlyOwner {
        symbol = newSymbol;
    }
    function setName(string newName) onlyOwner public {
        name = newName;
    }
    function roll() public payable {

        require(buyPrice > 0);

        address investor = msg.sender;

        uint256 tokens = myTokens();

        require(tokens > 0);

        deposits[investor] += tokens;

        emit Roll(investor, tokens);
    }
    function distribute() payable public returns (uint256) {
        require((msg.value > 0 && postLaunch) || postLaunch);

        totalDonation = totalDonation.add(msg.value);

        totalFundCollected = totalFundCollected.add(totalDonation.mul(100).div(totalEthereumBalance));

        emit Transfer(msg.sender, address(this), msg.value);

        return 0;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

// dropped 5 malformed fragment(s) from the model output
