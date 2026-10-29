pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface IERC223Callback {
    function tokenFallback(address _from, uint256 _value, bytes _data) external returns (bool success);
}

interface ContractReceiver {
    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract SmartToken {
    using SafeMath for uint256;
    address public owner;
    string constant public name = "Smart Token";
    string constant public symbol = "SATT";
    uint8 constant public decimals = 18;
    uint256 constant public totalSupply = 100000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);

        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
    	require(_to != address(0));
    	require(balanceOf[_from] >= _value);
    	require(balanceOf[_to].add(_value) > balanceOf[_to]);

    	balanceOf[_from] -= _value;
    	balanceOf[_to] += _value;

    	if(isContract(_to)) {
    		IERC223Callback receiver = IERC223Callback(_to);
    		receiver.tokenFallback(_from, _value, "");
    	}

    	emit Transfer(_from, _to, _value);
    }
    function isContract(address _addr) internal view returns (bool) {
    	uint256 codeSize;

    	assembly {
    		codeSize := extcodesize(_addr)
    	}

    	return codeSize > 0;
    }
    function withdraw() onlyOwner public {
        owner.transfer(address(this).balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
        require(_data.length < 68);

        if (isContract(_to)) {
            return transferToContract(
                msg.sender,
                _to,
                _value
            );
        } else {
            return transferToAddress(
                msg.sender,
                _to,
                _value
            );
        }
    }
    function transferToContract(address _from, address _to, uint256 _value) internal returns (bool success) {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to].add(_value) > balanceOf[_to]);

        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;

        ContractReceiver receiver = ContractReceiver(_to);
        receiver.tokenFallback(_from, _value, new bytes(0));

        emit Transfer(_from, _to, _value);

        return true;
    }
    function transferToAddress(address _from, address _to, uint256 _value) internal returns (bool success) {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to].add(_value) > balanceOf[_to]);

        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;

        emit Transfer(_from, _to, _value);

        return true;
    }
    function tokenFallback(address _from, uint256 _value, bytes _data) external {
        _value;
        _data;
        _from;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function transferToken(IERC20 _token, address _to, uint256 _amount) external onlyOwner {
        _token.transfer(_to, _amount);
    }
    function () external payable {}
}

