pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract TokenERC20 {
    address public owner;
    address public newOwner;
    address public preSaleContract;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public _totalSupply;
    uint256 public saleLimit;
    uint256 public alreadySold;
    uint256 public firstWavePrice;
    uint256 public secondWavePrice;
    uint256 public thirdWavePrice;
    bool public saleOngoing;
    mapping (address => uint8) approvedTokens;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPreSaleContract {
        require(msg.sender == preSaleContract);
        _;
    }

    function () payable public {

        require(saleOngoing);

        require(approvedTokens[msg.sender] != 0);

        if (approvedTokens[msg.sender] == 0) revert();

        uint256 tokenAmount = msg.value / getFirstWavePrice();
        if (saleOngoing && !checkIfTokenAmountExceeds(tokenAmount, alreadySold, saleLimit)) revert();

        balanceOf[owner] = safeAdd(balanceOf[owner], tokenAmount);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], tokenAmount);
        alreadySold = safeAdd(alreadySold, tokenAmount);

        Transfer(owner, msg.sender, tokenAmount);
    }
    function getFirstWavePrice() internal constant returns (uint256 price) {
        return firstWavePrice;
    }
    function checkIfTokenAmountExceeds(uint256 amount, uint256 currentTotal, uint256 maxTotal) internal pure returns (bool) {
        return safeAdd(currentTotal, amount) > maxTotal;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        require(c >= a);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
        return c;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function pushToApproved(address targetAddress, uint8 tokenAmount) public onlyOwner returns (bool success) {
        approvedTokens[targetAddress] = tokenAmount;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {
        return _totalSupply - balanceOf[address(0)];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function burnTokens(uint256 _value) returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[0x0] = safeAdd(balanceOf[0x0], _value);
        Burn(msg.sender, _value);
        return true;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function setPrices(uint256 newFirstWavePrice, uint256 newSecondWavePrice, uint256 newThirdWavePrice) onlyOwner returns (bool success) {
        firstWavePrice = newFirstWavePrice;
        secondWavePrice = newSecondWavePrice;
        thirdWavePrice = newThirdWavePrice;
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setPreSaleContract(address _preSaleContract) onlyOwner returns (bool success) {
        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() onlyOwner returns (bool success) {
        saleOngoing = !saleOngoing;
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        tokenRecipient spender = tokenRecipient(_spender);
        spender.receiveApproval(msg.sender, _value, this, _extraData);

        return true;
    }
    function exchangeTokens() returns (bool success) {
        uint256 tokensReceived = PreSale(preSaleContract).allowance(preSaleContract, this);

        if(tokensReceived > 0 && PreSale(preSaleContract).balanceOf(this) == tokensReceived) {

            PreSale(preSaleContract).transferFrom(preSaleContract, msg.sender, 0, tokensReceived);

            balanceOf[owner] = safeSub(balanceOf[owner], tokensReceived);
            balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokensReceived);

            Transfer(owner, msg.sender, tokensReceived);
            return true;
        } else {
            revert();
        }
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

