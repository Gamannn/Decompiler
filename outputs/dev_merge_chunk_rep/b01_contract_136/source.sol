pragma solidity ^0.4.24;

interface ERC20 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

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

interface ERC777 {

    function name() external view returns (string memory);

    function symbol() external view returns (string memory);

    function totalSupply() external view returns (uint256);

    function granularity() external view returns (uint256);

    function balanceOf(address owner) external view returns (uint256);

    function send(address to, uint256 amount) external;

    function send(address to, uint256 amount, bytes calldata userData) external;

    function authorizeOperator(address operator) external;

    function revokeOperator(address operator) external;

    function isOperatorFor(
        address operator,
        address tokenHolder
    )
        external
        view
        returns (bool);

    function operatorSend(
        address from,
        address to,
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
        external;

    function defaultOperators() external view returns (address[] memory);

    function operatorAdditionAllowed(address operator, address tokenHolder) external view returns(bool);

    function operatorSubtractionAllowed(address operator, address tokenHolder) external view returns(bool);

    function operatorAmountAdded(address operator, address tokenHolder, uint256 amount) external;

    function operatorAmountRemoved(address operator, address tokenHolder, uint256 amount) external;

    function operatorBurn(
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
        external;

    function operatorBurnFrom(
        address from,
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
        external;
}

contract ERC20Token {
    address public owner;
    mapping (address => bool) public isERC777;
    mapping (address => mapping (address => bool)) public isApproved;
    mapping (address => mapping (address => uint256)) public balanceOf;
    mapping (address => uint256) public allowance;
    mapping (address => bool) public isSpender;
    address constant public ETH = 0x0;
    address public latestSpender;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event Withdrawal(address indexed _token, uint256 _amount);

    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    )
    public
    {
        if (!isERC777[msg.sender]) {
            if (!isERC777[msg.sender])
                isERC777[msg.sender] = true;
        }

        transfer(operator, from, to, value);
    }
    function setERC777(address _token) external onlyOwner {
        isERC777[_token] = true;
    }
    function isOwner(address _addr) public view returns (bool) {
        return owner == _addr;
    }
    function withdrawOverflow(address _token) public {
        require(isOwner(msg.sender));
        uint256 _amount = overflow(_token);
        withdraw(_token, msg.sender, _amount);
    }
    function overflow(address _token) internal view returns(uint256) {
        if (_token == ETH) {
            return address(this).balance - allowance[_token];
        } else {
            uint256 _balance = ERC20(_token).balanceOf(this);
            assert(_balance > allowance[_token]);
            return _balance - allowance[_token];
        }
    }
    function withdraw(address _token, address _to, uint256 _amount) internal {
        if (_token == ETH) {
            _to.transfer(_amount);
        } else {
            require(ERC20(_token).transfer(_to, _amount));
        }
    }
    function unsetERC777(address _token) external onlyOwner {
        isERC777[_token] = false;
    }
    function tokenFallback(address _from, uint256 _value, bytes _data) external {

        transfer(this, _from, _value);
    }
    function approve(address _spender) external {
        require(isSpender[_spender]);
        isApproved[msg.sender][_spender] = true;
        emit Approval(msg.sender, _spender, 0);
    }
    function addSpender(address spender) external onlyOwner {
        require(spender != 0x0);
        isSpender[spender] = true;
        latestSpender = spender;
        emit Approval(owner, spender, 0);
    }
    function transfer(address _token, address _from, address _to, uint256 _amount) external {
        require(isSpender[msg.sender]);
        require(isApproved[_from][msg.sender]);
        require(_amount > 0);

        balanceOf[_token][_to] = SafeMath.sub(balanceOf[_token][_to], _amount);
        balanceOf[_token][_from] = SafeMath.add(balanceOf[_token][_from], _amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function withdraw(address _token, uint256 _amount) public {
        require(balanceOf(_token, msg.sender) >= _amount);

        balanceOf[_token][msg.sender] = safeSub(balanceOf[_token][msg.sender], _amount);
        allowance[_token][msg.sender] = safeSub(allowance[_token][msg.sender], _amount);

        transferTokens(_token, msg.sender, _amount);

        emit Withdrawal(_token, _amount);
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (x < y) revert();
        return x - y;
    }
    function transferTokens(address _token, address _to, uint256 _amount) private {
        if (_token == ETH) {
            _to.transfer(_amount);
        } else if (isERC777[_token]) {
            ERC777(_token).send(_to, _amount, "");
        } else {
            require(ERC20(_token).transfer(_to, _amount));
        }
    }
    function unapprove(address _spender) external {
        isApproved[msg.sender][_spender] = false;
        emit Approval(msg.sender, _spender, 0);
    }
}


// dropped 1 malformed fragment(s) from the model output
