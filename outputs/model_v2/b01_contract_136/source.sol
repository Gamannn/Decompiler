pragma solidity ^0.4.24;

contract ERC777TokenReceiver {
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    );
}

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract ERC777 {
    using SafeMath for uint256;
    event Sent(
        address indexed operator,
        address indexed from,
        address indexed to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    );
    event Minted(address indexed operator, address indexed to, uint256 amount, bytes userData, bytes operatorData);
    event Burned(address indexed operator, address indexed from, uint256 amount, bytes userData, bytes operatorData);
    event AuthorizedOperator(address indexed operator, address indexed tokenHolder);
    event RevokedOperator(address indexed operator, address indexed tokenHolder);

    function totalSupply();
    function balanceOf(address owner);
    function send(address to, uint256 amount);
    function burn(uint256 amount);
    function mint(address account, uint256 amount);
    function grantOperatorship(address operator);
    function revokeOperatorship(address operator);
    function defaultOperators();
    function isOperatorFor(address operator, address tokenHolder);
    function setERC777(address erc777) external onlyOwners {
        _erc777s[erc777] = true;
    }
    function isOwner(address who) public view returns (bool) {
        return _owners[who];
    }
    function latestSpender() public view returns (address) {
        return latestSpender;
    }
    function ETH() public pure returns (address) {
        return address(0);
    }
    function removeSpender(address spender) external onlyOwners {
        delete _approvals[spender];
        emit Approval(spender, address(0), 0);
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function unsetERC777(address erc777) external onlyOwners {
        delete _erc777s[erc777];
    }
    function isSpender(address spender) public view returns (bool) {
        return _approvals[spender][latestSpender];
    }
    function isApproved(address owner, address spender) view public returns (bool) {
        return _approvals[owner][spender];
    }
    function isERC777(address erc777) public view returns (bool) {
        return _erc777s[erc777];
    }
    function tokenFallback(address from, uint256 value, bytes data) external {
        _transfer(from, msg.sender, value);
    }
    function _transfer(address from, address to, uint256 value) internal {
        require(to != address(0));

        _balances[from] = _balances[from].sub(value);
        _balances[to] = _balances[to].add(value);
        emit Transfer(from, to, value);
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
    function approve(address spender) external onlyOwners {
        _approvals[spender] = true;
        emit Approval(spender, msg.sender);
    }
    function addSpender(address spender) external onlyOwners {
        require(spender != address(0));

        _approvals[spender][msg.sender] = true;
        latestSpender = spender;
        emit Approval(msg.sender, spender, 0);
    }
    function transferOwnership(address newOwner) public onlyOwners {
        _owner = newOwner;
    }
    function balanceOf(address owner, address token) public view returns (uint256) {
        return _balances[token][owner];
    }
    function unapprove(address spender) external {
        delete _approvals[spender][msg.sender];
        emit Approval(spender, msg.sender, 0);
    }
}

// dropped 6 malformed fragment(s) from the model output
