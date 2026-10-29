pragma solidity ^0.4.18;

interface PreSale { function allowance(address owner, address spender) external view returns (uint256); function balanceOf(address account) external view returns (uint256); function transferFrom(address sender, address recipient, uint256 amount) external; }

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenERC20 {
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    using SafeMath for uint256;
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
    mapping (address => uint8) approvedFor;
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

        require(approvedFor[msg.sender] != 0);

        uint256 tokensBought;
        if (approvedFor[msg.sender] == 0) {

            tokensBought = msg.value / firstWavePrice;
        } else if (approvedFor[msg.sender] == 1) {

            tokensBought = msg.value / secondWavePrice;
        } else if (approvedFor[msg.sender] == 2) {

            tokensBought = msg.value / thirdWavePrice;
        }

        require(tokensBought >= 1);

        require(tokensBought * firstWavePrice == msg.value || tokensBought * secondWavePrice == msg.value || tokensBought * thirdWavePrice == msg.value);

        if (saleOngoing && !((balanceOf[owner].add(tokensBought)) <= saleLimit)) {

            revert();
        }

        balanceOf[owner] = safeSub(balanceOf[owner], tokensBought);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokensBought);
        alreadySold = safeAdd(alreadySold, tokensBought);

        Transfer(owner, msg.sender, tokensBought);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        Approval(msg.sender, spender, value);
        return true;
    }
    function pushToApproved(address _addr, uint8 _wave) onlyOwner returns (bool success) {
        approvedFor[_addr] = _wave;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function burnTokens(uint256 _value) public returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[address(0)] = safeAdd(balanceOf[address(0)], _value);
        Burn(msg.sender, _value);
        return true;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function setPrices(uint256 newFirstWavePrice, uint256 newSecondWavePrice, uint256 newThirdWavePrice) public onlyOwner returns (bool success) {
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
    function setPreSaleContract(address _preSaleContract) public onlyOwner returns (bool success) {
        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() onlyOwner returns (bool success) {
        saleOngoing = true;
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
        uint256 tokens = PreSale(preSaleContract).allowance(this, msg.sender);

        require(tokens > 0 && tokens == PreSale(preSaleContract).balanceOf(msg.sender));

        PreSale(preSaleContract).transferFrom(msg.sender, address(0), tokens);

        balanceOf[owner] = safeSub(balanceOf[owner], tokens);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokens);

        Transfer(owner, msg.sender, tokens);
        return true;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

