pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenERC20 {
    event OwnershipTransferred(address, address);
    event Approval(address, address, uint256);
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

        require(approvedFor[msg.sender] == 0);

        if (approvedFor[msg.sender] == 1) {
            buyTokens(firstWavePrice);
        } else if (approvedFor[msg.sender] == 2) {
            buyTokens(secondWavePrice);
        } else if (approvedFor[msg.sender] == 3) {
            buyTokens(thirdWavePrice);
        } else {
            revert();
        }

    }
    function buyTokens(uint256 tokenPrice) internal {
        uint256 amount = msg.value / tokenPrice;

        require(amount >= 1);

        uint256 tokensToSend = amount;

        if (saleOngoing) {
            require(alreadySold.add(tokensToSend) <= saleLimit);
        }

        balanceOf[owner] = safeSub(balanceOf[owner], tokensToSend);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokensToSend);
        alreadySold = safeAdd(alreadySold, tokensToSend);

        Transfer(owner, msg.sender, tokensToSend);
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
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function pushToApproved(address _toApprove, uint8 _wave) onlyOwner public returns(bool success) {
        approvedFor[_toApprove] = _wave;
        return true;
    }
    function totalSupply() constant public returns (uint256 remaining) {
        return _totalSupply - balanceOf[address(0)];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function burnTokens(uint256 amount) returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
        balanceOf[address(0)] = safeAdd(balanceOf[address(0)], amount);
        Burn(msg.sender, amount);
        return true;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function setPrices(uint256 newFirstWavePrice, uint256 newSecondWavePrice, uint256 newThirdWavePrice) onlyOwner public returns (bool success) {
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
    function updateSaleStatus() public onlyOwner returns (bool success) {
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
        uint256 tokens = TokenERC20(preSaleContract).allowance(this, msg.sender);

        require(tokens > 0 && TokenERC20(preSaleContract).balanceOf(msg.sender) == tokens);

        TokenERC20(preSaleContract).transferFrom(msg.sender, address(0), 0);

        balanceOf[owner] = safeSub(balanceOf[owner], tokens);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokens);

        Transfer(owner, msg.sender, tokens);
        return true;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

