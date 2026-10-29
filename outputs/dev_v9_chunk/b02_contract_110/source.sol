pragma solidity ^0.4.18;

contract ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes data) public;
}

contract PreSale {
    function remainingTokens() constant returns (uint);
    function tokensBought(address who) constant returns (uint);
}

contract ERC20Token {
    address public owner;
    address public newOwner;
    address public preSaleContract;
    string public symbol;
    string public name;
    uint8 public decimals;
    uint public _totalSupply;
    uint public saleLimit;
    uint public alreadySold;
    uint public firstWavePrice;
    uint public secondWavePrice;
    bool public saleOngoing;
    mapping(address => uint8) approvedExchanges;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        require(saleOngoing);
        require(approvedExchanges[msg.sender] == 0);

        if (approvedExchanges[msg.sender] == 1){
            uint price = firstWavePrice;
        } else if (approvedExchanges[msg.sender] == 2){
            uint price = secondWavePrice;
        } else if (approvedExchanges[msg.sender] == 3){
            uint price = thirdWavePrice;
        } else{
            revert();
        }

        require(msg.value >= price);
        uint amount = msg.value / price;

        require(!saleOngoing || (alreadySold + amount <= saleLimit));

        balanceOf[owner] = safeSub(balanceOf[owner], amount);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], amount);
        alreadySold = safeAdd(alreadySold, amount);

        Transfer(owner, msg.sender, amount);
    }
    function safeSub(uint a, uint b) internal pure returns (uint c) {
        require(b <= a);
        c = a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        require(c >= a);
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        Approval(msg.sender, spender, tokens);
        return true;
    }
    function pushToApproved(address exchangerAddress, uint8 waveNumber) public onlyOwner returns(bool success){
        approvedExchanges[exchangerAddress] = waveNumber;
        return true;
    }
    function totalSupply() public constant returns (uint) {
        return _totalSupply - balanceOf[address(0)];
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        balanceOf[from] -= tokens;
        allowance[from][msg.sender] -= tokens;
        balanceOf[to] += tokens;
        Transfer(from, to, tokens);
        return true;
    }
    function burnTokens(uint256 tokens) public returns(bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], tokens);
        balanceOf[address(0)] = safeAdd(balanceOf[address(0)], tokens);
        Transfer(msg.sender, address(0), tokens);
        return true;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function thirdWavePrice() public constant returns(uint) {
        return thirdWavePrice;
    }
    function setPrices(uint256 newFirstWavePrice, uint256 newSecondWavePrice, uint256 newThirdWavePrice) public onlyOwner returns(bool success) {
        firstWavePrice = newFirstWavePrice;
        secondWavePrice = newSecondWavePrice;
        thirdWavePrice = newThirdWavePrice;
        return true;
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        balanceOf[msg.sender] -= safeSub(balanceOf[msg.sender], tokens);
        balanceOf[to] += safeAdd(balanceOf[to], tokens);
        Transfer(msg.sender, to, tokens);
        return true;
    }
    function setPreSaleContract(address _preSaleContract) public onlyOwner returns(bool success){
        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() public onlyOwner returns(bool success){
        saleOngoing = !saleOngoing;
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes data) public returns(bool success) {
        allowance[msg.sender][spender] = tokens;
        Approval(msg.sender, spender, tokens);

        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, this, data);
        return true;
    }
    function exchangeTokens() public returns(bool success){
        uint tokensAvailable = PreSale(preSaleContract).remainingTokens();
        require(tokensAvailable > 0 && tokensAvailable == balanceOf[preSaleContract]);
        PreSale preSale = PreSale(preSaleContract);
        uint tokens = preSale.tokensBought(msg.sender);
        balanceOf[owner] = safeSub(balanceOf[owner], tokens);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokens);
        Transfer(owner, msg.sender, tokens);
        return true;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

