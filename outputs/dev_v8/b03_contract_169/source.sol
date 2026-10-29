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

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract GTC {
    string public name = "GTC";
    uint8 public decimals = 0;
    string public symbol = "GTC";
    address public _owner;
    address public dev = msg.sender;
    uint256 constant private MAX_UINT256 = 2**256 - 1;
    uint256 public _totalSupply = 0;
    uint256 public tokens = 0;
    uint256 payRate = 0.001 ether;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newTokens) onlyOwner public {
        tokens = SafeMath.add(tokens,newTokens);
    }
    function changeOwner(address _newOwner) public onlyOwner {
        _owner = _newOwner;
    }
    function transfer(address _to, uint256 _value) public {
          require(balanceOf[msg.sender] >= _value);

    balanceOf[msg.sender] = SafeMath.sub(balanceOf[msg.sender], _value);
          balanceOf[_to] = SafeMath.add(balanceOf[_to], _value);
          Transfer(msg.sender, _to, _value);
      }
    function transfer(address _to, uint256 _value, bytes _extraData) public {

        require(balanceOf[msg.sender] >= _value);

        uint codeLength;

        assembly {
            codeLength := extcodesize(_to)
        }

        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);

        tokenRecipient spender = tokenRecipient(_to);

        spender.receiveApproval(msg.sender, _value, this, _extraData);

    }
    function safeWithdrawal(address _receiver, uint256 _amount) onlyOwner public {
        uint amount = _amount * 1e18;
        require(amount < this.balance);
        _receiver.transfer(amount);
    }
    function changePayRate(uint256 _payRate) onlyOwner public {
        require(_payRate >= 0);
        payRate = _payRate;
    }
    function () payable public {
        createTokens();
    }
    function createTokens() private returns(bytes32) {
        require(msg.value > 0);

        tokens = msg.value / 1 ether;
        uint256 amount = tokens * _totalSupply;

        require(payRate >= amount);

        _totalSupply = sub(_totalSupply, amount);
        balanceOf[msg.sender] = add(balanceOf[msg.sender], amount);

        Transfer(this, msg.sender, amount);

        return(keccak256(amount));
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

