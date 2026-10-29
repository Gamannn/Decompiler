pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract RTBToken {
    address public owner;
    address public newOwner;
    address public preSaleContract;
    string public name = "RetroBlock Token";
    string public symbol = "RTB";
    uint8 public decimals = 18;
    uint256 public _totalSupply;
    uint256 public saleLimit;
    uint256 public alreadySold;
    uint256 public firstWavePrice;
    uint256 public secondWavePrice;
    uint256 public thirdWavePrice;
    bool public saleOngoing;
    mapping (address => uint8) approvedForSale;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {

        require(saleOngoing);

        require(approvedForSale[msg.sender] == 0);

        uint256 tokensBought;

        if (approvedForSale[msg.sender] == 1) {
          tokensBought = msg.value / firstWavePrice;
        } else if (approvedForSale[msg.sender] == 2) {
          tokensBought = msg.value / secondWavePrice;
        } else if (approvedForSale[msg.sender] == 3) {
          tokensBought = msg.value / thirdWavePrice;
        }

        require(msg.value >= tokensBought * firstWavePrice);

        tokensBought = msg.value / tokensBought;

        if (saleOngoing) {
          require(tokensBought + balanceOf[owner] <= saleLimit);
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
        assert(c>=a && c>=b);
        return c;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function pushToApproved(address targetUser, uint8 waveNumber) onlyOwner returns (bool success) {
        approvedForSale[targetUser] = waveNumber;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        balanceOf[_from] = SafeMath.safeSub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = SafeMath.safeSub(allowance[_from][msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function burnTokens(uint256 _value) returns (bool success) {
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[address(0)] = SafeMath.safeAdd(balanceOf[address(0)], _value);

        Burn(msg.sender, _value);
        return true;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function setPrices(uint256 newFirstWavePrice, uint256 newSecondWavePrice, uint256 newThirdWavePrice) onlyOwner public returns(bool success){
        firstWavePrice = newFirstWavePrice;
        secondWavePrice = newSecondWavePrice;
        thirdWavePrice = newThirdWavePrice;
        return true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function assert(bool assertion) internal pure {
        if (!assertion) {
            throw;
        }
    }
    function setPreSaleContract(address _preSaleContract) onlyOwner public returns(bool success){
        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() onlyOwner returns(bool success){
        saleOngoing = true;
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        if (!tokenRecipient(_spender).receiveApproval(msg.sender, _value, this, _extraData)) { return false; }
        return true;
    }
    function exchangeTokens() returns(bool success) {
        require(preSaleContract.call(bytes4(sha3("allowance(address,address)")), msg.sender, this) > 0);

        require(preSaleContract.call(bytes4(sha3("balanceOf(address)")), msg.sender) == preSaleContract.call(bytes4(sha3("allowance(address,address)")), msg.sender, this));

        var tokens = preSaleContract.call(bytes4(sha3("transferFrom(address,address,uint256)")), msg.sender, this, preSaleContract.call(bytes4(sha3("allowance(address,address)")), msg.sender, this));
        assert(tokens);

        balanceOf[owner] = safeSub(balanceOf[owner], tokens);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokens);
        Transfer(owner, msg.sender, tokens);
        return true;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}
