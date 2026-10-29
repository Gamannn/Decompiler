pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract SofinToken {
    event Approval(address, address, uint256);
    event Transfer(uint256, address, address);
    using SafeMath for uint256;
    string public constant name = "SOFIN";
    string public constant symbol = "SOFIN";
    uint256 public constant decimals = 18;
    uint256 public totalSupply = 0;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public multiSigWallet;
    address public owner;
    bool public active = false;
    uint256 public oneTokenInWei = 1 finney;
    event Burn(address indexed burner, uint256 value);
    event Mint(address indexed to, uint256 value);

    function () payable public {
        buy();
    }
    function buy() internal {
        require(active);

        require(msg.value > 0);

        uint256 tokensToMint = msg.value.mul(1 ether).div(oneTokenInWei);

        require(totalSupply.add(tokensToMint) > totalSupply);

        balanceOf[msg.sender] += tokensToMint;
        totalSupply = totalSupply.add(tokensToMint);

        Transfer(this, msg.sender, tokensToMint);
        Transfer(0x0, msg.sender, tokensToMint);
        Transfer(msg.sender, this, msg.value);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        var _allowance = allowance[_from][msg.sender];

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function withdraw() external {
        require(msg.sender == owner);

        multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _value) public {
        require(_value > 0);

        address burner = msg.sender;
        balanceOf[burner] = balanceOf[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(burner, _value);
    }
    function finalize() external {
        require(msg.sender == owner);

        active = true;

        Finalized();
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balanceOf[_owner];
    }
    function token_creation_cap() public view returns (uint256) {
        return token_creation_cap;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setTokenPriceInWei(uint256 _oneTokenInWei) public {
        require(msg.sender == owner);
        oneTokenInWei = _oneTokenInWei;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowance[_owner][_spender];
    }
    function mintTokens(address _to, uint256 _value) external {
        require(msg.sender == owner);

        uint256 amount = _value.mul(1 ether);

        uint256 newTotalSupply = totalSupply.add(amount);

        require(newTotalSupply > totalSupply);

        balanceOf[_to] += amount;
        totalSupply = newTotalSupply;

        Mint(_to, amount);
        Transfer(this, _to, amount);
    }
}

